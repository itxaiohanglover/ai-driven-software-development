import asyncio
import hashlib
import hmac
import json

import httpx
import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from core import ReviewFailure, Settings, parse_review, review_diff, total_score
from webhook import create_app


@pytest.fixture
def settings(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    for name in ("WEBHOOK_SECRET", "MODEL_KEY", "MODEL_NAME", "MODEL_URL",
                 "MAX_DIFF_CHARS", "TIMEOUT_SECONDS"):
        monkeypatch.delenv("REVIEWER_" + name, raising=False)
    return Settings(_env_file=None, webhook_secret="test", model_key="fake-key",
                    model_name="test-model")


@pytest.fixture
def result():
    return {
        "scores": dict(zip(("code_style", "bugs", "security", "performance",
                            "maintainability", "test_support"), (85, 80, 90, 75, 85, 70))),
        "comments": [{"file": "app.py", "line": 12, "severity": "high",
                      "category": "security", "evidence": "SQL 字符串拼接",
                      "message": "请核对参数是否来自不可信输入"}],
        "summary": "需复核安全问题",
    }


def test_missing_settings_isolated_from_dotenv(settings, tmp_path):
    (tmp_path / ".env").write_text("REVIEWER_MODEL_KEY=real-value\n")
    with pytest.raises(ValidationError) as error:
        Settings(_env_file=None)
    assert {item["loc"][0] for item in error.value.errors()} >= {
        "model_key", "model_name", "webhook_secret"
    }


def test_score_is_reproducible_not_a_gate(result):
    review = parse_review(json.dumps(result), {"app.py": {12}})
    assert total_score(review.scores) == 81
    assert review.comments[0].severity == "high"


@pytest.mark.parametrize("mutation", ["missing", "range", "extra", "type", "location"])
def test_invalid_contract(result, mutation):
    if mutation == "missing":
        del result["scores"]["security"]
    elif mutation == "range":
        result["scores"]["security"] = 101
    elif mutation == "extra":
        result["approved"] = True
    elif mutation == "type":
        result["scores"]["security"] = "90"
    else:
        result["comments"][0]["line"] = 13
    with pytest.raises(ReviewFailure):
        parse_review(json.dumps(result), {"app.py": {12}})


@pytest.mark.parametrize("raw", ["", "not json", "```json\n{}\n```"])
def test_no_regex_salvage(raw):
    with pytest.raises(ReviewFailure, match="invalid_result"):
        parse_review(raw, {})


@pytest.mark.parametrize("mode,reason", [
    ("ok", None), ("timeout", "model_timeout"), ("http", "model_http_error"),
    ("envelope", "invalid_envelope"), ("invalid", "invalid_result"),
    ("large", "diff_too_large"), ("empty", "empty_diff"),
])
def test_model_adapter(settings, result, mode, reason):
    calls = []

    def handler(request):
        calls.append(request)
        body = json.loads(request.content)
        assert body["model"] == "test-model"
        assert "test_support" in body["messages"][0]["content"]
        if mode == "timeout":
            raise httpx.ReadTimeout("fake-key", request=request)
        if mode == "http":
            return httpx.Response(503, text="fake-key")
        if mode == "envelope":
            return httpx.Response(200, json={"choices": []})
        content = "invalid" if mode == "invalid" else json.dumps(result)
        return httpx.Response(200, json={"choices": [{"message": {"content": content}}]})

    async def run():
        async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as client:
            diff = "x" * 12001 if mode == "large" else "" if mode == "empty" else "+ query"
            return await review_diff(diff, {"app.py": {12}}, settings, client)

    if reason:
        with pytest.raises(ReviewFailure, match=reason) as error:
            asyncio.run(run())
        assert "fake-key" not in str(error.value)
    else:
        assert asyncio.run(run()).comments[0].line == 12
    assert len(calls) == (0 if mode in {"large", "empty"} else 1)


def signed(body, event="pull_request", delivery="delivery-1"):
    return {
        "X-Hub-Signature-256": "sha256=" + hmac.new(b"secret", body, hashlib.sha256).hexdigest(),
        "X-GitHub-Event": event, "X-GitHub-Delivery": delivery,
    }


@pytest.fixture
def payload():
    return {"action": "opened", "number": 1, "repository": {"full_name": "demo/book"},
            "pull_request": {"head": {"sha": "a" * 40}}}


def test_bad_signature_also_rejects_ping():
    async def run(*args):
        pytest.fail("不能调用审查")
    app = create_app("secret", "demo/book", run)
    response = TestClient(app).post("/webhook", content=b"{}", headers={"X-GitHub-Event": "ping"})
    assert response.status_code == 401
    assert app.state.records == {}


@pytest.mark.parametrize("event,status", [("ping", "pong"), ("push", "ignored")])
def test_valid_non_review_event(event, status):
    async def run(*args):
        pytest.fail("不能调用审查")
    body = b"{}"
    client = TestClient(create_app("secret", "demo/book", run))
    response = client.post("/webhook", content=body, headers=signed(body, event))
    assert response.status_code == 200
    assert response.json()["status"] == status


def test_invalid_json():
    async def run(*args):
        pytest.fail("不能调用审查")
    body = b"not-json"
    client = TestClient(create_app("secret", "demo/book", run))
    assert client.post("/webhook", content=body, headers=signed(body)).status_code == 400


@pytest.mark.parametrize("fail", [False, True])
def test_accept_and_callback_result_and_duplicate(payload, fail):
    calls = []

    async def run(repo, number, sha):
        calls.append((repo, number, sha))
        if fail:
            raise ReviewFailure("model_timeout")

    app = create_app("secret", "demo/book", run)
    client = TestClient(app)
    body = json.dumps(payload).encode()
    response = client.post("/webhook", content=body, headers=signed(body))
    assert response.status_code == 202
    assert response.json()["status"] == "accepted"
    # TestClient 等待后台回调完成后才返回，不能据此测量真实 HTTP 响应时延。
    assert app.state.records["delivery-1"]["status"] == ("failed" if fail else "published")
    duplicate = client.post("/webhook", content=body, headers=signed(body))
    assert duplicate.json()["status"] == "duplicate"
    assert len(calls) == 1


def test_repository_scope(payload):
    async def run(*args):
        pytest.fail("不能调用审查")
    payload["repository"]["full_name"] = "other/repo"
    body = json.dumps(payload).encode()
    app = create_app("secret", "demo/book", run)
    assert TestClient(app).post("/webhook", content=body, headers=signed(body)).status_code == 403
    assert app.state.records == {}
