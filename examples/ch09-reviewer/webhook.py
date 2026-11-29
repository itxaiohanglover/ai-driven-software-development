"""单进程练习入口。内存记录和 BackgroundTasks 不提供持久化保证。"""
import hashlib
import hmac
import json
import re
from collections.abc import Awaitable, Callable

from fastapi import BackgroundTasks, FastAPI, HTTPException, Request

from core import ReviewFailure


def create_app(
    secret: str, allowed_repo: str,
    run_review: Callable[[str, int, str], Awaitable[None]],
) -> FastAPI:
    app = FastAPI()
    records: dict[str, dict] = {}
    app.state.records = records

    async def process(delivery: str, repo: str, number: int, sha: str):
        records[delivery]["status"] = "running"
        try:
            # 回调负责读取指定版本、审查、保存结果并回写评论。
            await run_review(repo, number, sha)
        except ReviewFailure as exc:
            records[delivery].update(status="failed", reason=str(exc))
        except Exception:
            records[delivery].update(status="failed", reason="internal_error")
        else:
            records[delivery]["status"] = "published"

    @app.post("/webhook")
    async def webhook(request: Request, background: BackgroundTasks):
        body = bytearray()
        async for chunk in request.stream():
            body.extend(chunk)
            if len(body) > 1_000_000:
                raise HTTPException(413, "payload_too_large")
        expected = "sha256=" + hmac.new(
            secret.encode(), body, hashlib.sha256
        ).hexdigest()
        actual = request.headers.get("X-Hub-Signature-256", "")
        if not hmac.compare_digest(expected.encode(), actual.encode()):
            raise HTTPException(401, "invalid_signature")
        try:
            payload = json.loads(body)
        except (ValueError, UnicodeDecodeError):
            raise HTTPException(400, "invalid_json") from None
        if not isinstance(payload, dict):
            raise HTTPException(400, "invalid_payload")
        event = request.headers.get("X-GitHub-Event")
        if event == "ping":
            return {"status": "pong"}
        if event != "pull_request" or payload.get("action") not in {
            "opened", "synchronize"
        }:
            return {"status": "ignored"}
        try:
            repo = payload["repository"]["full_name"]
            number = payload["number"]
            sha = payload["pull_request"]["head"]["sha"]
        except (KeyError, TypeError):
            raise HTTPException(400, "invalid_payload") from None
        if repo != allowed_repo:
            raise HTTPException(403, "repository_not_allowed")
        if (type(number) is not int or number <= 0 or not isinstance(sha, str)
                or re.fullmatch(r"[0-9a-f]{40}", sha) is None):
            raise HTTPException(400, "invalid_payload")
        delivery = request.headers.get("X-GitHub-Delivery", "")
        if not delivery or len(delivery) > 100:
            raise HTTPException(400, "invalid_delivery")
        if delivery in records:
            return {"status": "duplicate", "delivery_id": delivery}
        records[delivery] = {"status": "pending", "head_sha": sha}
        background.add_task(process, delivery, repo, number, sha)
        # 响应发送后才执行进程内回调；不等于持久入队。
        from fastapi.responses import JSONResponse
        return JSONResponse(
            status_code=202, content={"status": "accepted", "delivery_id": delivery}
        )

    return app
