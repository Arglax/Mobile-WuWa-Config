#!/usr/bin/env python3
import json
import os
import sys

TOPIC = "release-updates"

# Used when NOTIFY_TITLE / NOTIFY_BODY are empty. {version} comes from the release tag.
DEFAULT_TITLE = "WuWa {version} Configs are underway"
DEFAULT_BODY = "GitHub is reorganized. Expected {version} configs by next week."


def tag_to_version(tag: str) -> str:
    """v4-0-1 -> 4.0.1"""
    return tag.removeprefix("v").replace("-", ".")


def build_message(tag: str) -> dict:
    version = tag_to_version(tag)
    title = os.environ.get("NOTIFY_TITLE", "").strip() or DEFAULT_TITLE
    body = os.environ.get("NOTIFY_BODY", "").strip() or DEFAULT_BODY
    return {
        "message": {
            "topic": TOPIC,
            "notification": {
                "title": title.replace("{version}", version),
                "body": body.replace("{version}", version),
            },
            "data": {
                "release_tag": tag,
            },
            "android": {
                "priority": "high",
                "notification": {
                    "channel_id": "release_updates",
                },
            },
        }
    }


def main() -> int:
    args = [a for a in sys.argv[1:] if a != "--dry-run"]
    message = build_message(args[0] if args else "latest")
    print(json.dumps(message, indent=2, ensure_ascii=False))
    if "--dry-run" in sys.argv:
        return 0

    import requests
    from google.auth.transport.requests import Request
    from google.oauth2 import service_account

    sa_raw = os.environ.get("FCM_SERVICE_ACCOUNT_JSON")
    if not sa_raw:
        print("ERROR: FCM_SERVICE_ACCOUNT_JSON is not set", file=sys.stderr)
        return 1

    sa_info = json.loads(sa_raw)
    project_id = sa_info["project_id"]

    credentials = service_account.Credentials.from_service_account_info(
        sa_info, scopes=["https://www.googleapis.com/auth/firebase.messaging"]
    )
    credentials.refresh(Request())

    resp = requests.post(
        f"https://fcm.googleapis.com/v1/projects/{project_id}/messages:send",
        headers={
            "Authorization": f"Bearer {credentials.token}",
            "Content-Type": "application/json",
        },
        json=message,
        timeout=30,
    )

    print(resp.status_code, resp.text)
    resp.raise_for_status()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
