"""Run the Webhook exercise on loopback with synthetic data and a stub reviewer."""

import argparse
import hashlib
import hmac
import json
from urllib.request import Request, urlopen

import uvicorn

from webhook import create_app

HOST = "127.0.0.1"
SECRET = "exercise-only"
REPOSITORY = "demo/reviewer"


async def demo_review(repo: str, number: int, sha: str) -> None:
    print(f"Mock reviewer: {repo} PR #{number} at {sha[:7]}", flush=True)


def send(event: str, port: int) -> None:
    payload = {"zen": "Local exercise"}
    if event == "pr":
        payload = {
            "action": "opened",
            "repository": {"full_name": REPOSITORY},
            "number": 42,
            "pull_request": {"head": {"sha": "a" * 40}},
        }
    body = json.dumps(payload).encode("utf-8")
    signature = hmac.new(SECRET.encode(), body, hashlib.sha256).hexdigest()
    request = Request(
        f"http://{HOST}:{port}/webhook",
        data=body,
        headers={
            "Content-Type": "application/json",
            "X-GitHub-Event": "pull_request" if event == "pr" else "ping",
            "X-GitHub-Delivery": "demo-pr-01" if event == "pr" else "demo-ping-01",
            "X-Hub-Signature-256": f"sha256={signature}",
        },
    )
    with urlopen(request, timeout=10) as response:
        print(f"HTTP {response.status} {response.read().decode('utf-8')}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("serve", "ping", "pr"))
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()

    if args.action == "serve":
        app = create_app(SECRET, REPOSITORY, demo_review)
        uvicorn.run(app, host=HOST, port=args.port)
    else:
        send(args.action, args.port)


if __name__ == "__main__":
    main()
