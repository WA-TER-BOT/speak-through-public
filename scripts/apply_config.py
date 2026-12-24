#!/usr/bin/env python3
"""根据环境变量生成 site/account-config.js。"""

from __future__ import annotations

import json
import os
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE_DIR = ROOT / "site"
CONFIG_PATH = SITE_DIR / "account-config.js"
ENV_PATH = ROOT / ".env"

ENDPOINT_RE = re.compile(r"^https://[a-z0-9-]+\.cloud\.appwrite\.io/v1/?$")
ID_RE = re.compile(r"^\w[\w.-]{0,35}$")


def load_dotenv(path: Path) -> None:
    if not path.is_file():
        return
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip("'").strip('"')
        os.environ.setdefault(key, value)


def truthy(value: str | None) -> bool:
    return str(value or "").strip().lower() in {"1", "true", "yes", "on"}


def build_config() -> dict[str, object]:
    enabled = truthy(os.environ.get("SPEAK_ACCOUNT_ENABLED"))
    endpoint = os.environ.get("SPEAK_APPWRITE_ENDPOINT", "").strip()
    project_id = os.environ.get("SPEAK_APPWRITE_PROJECT_ID", "").strip()
    function_id = os.environ.get("SPEAK_APPWRITE_FUNCTION_ID", "").strip()

    if not enabled:
        return {
            "enabled": False,
            "endpoint": "",
            "projectId": "",
            "functionId": "",
        }

    if not ENDPOINT_RE.match(endpoint):
        raise SystemExit(
            "SPEAK_ACCOUNT_ENABLED=true 时，SPEAK_APPWRITE_ENDPOINT 必须是 "
            "https://<region>.cloud.appwrite.io/v1"
        )
    if not ID_RE.match(project_id) or not ID_RE.match(function_id):
        raise SystemExit(
            "SPEAK_ACCOUNT_ENABLED=true 时，需要填写有效的 "
            "SPEAK_APPWRITE_PROJECT_ID 和 SPEAK_APPWRITE_FUNCTION_ID"
        )

    return {
        "enabled": True,
        "endpoint": endpoint.rstrip("/"),
        "projectId": project_id,
        "functionId": function_id,
    }


def write_config(config: dict[str, object]) -> None:
    SITE_DIR.mkdir(parents=True, exist_ok=True)
    enabled = "true" if config["enabled"] else "false"
    CONFIG_PATH.write_text(
        "window.SPEAK_ACCOUNT_CONFIG=Object.freeze({"
        f"enabled:{enabled},"
        f"endpoint:{json.dumps(config['endpoint'])},"
        f"projectId:{json.dumps(config['projectId'])},"
        f"functionId:{json.dumps(config['functionId'])}"
        "});\n",
        encoding="utf-8",
    )


def main() -> None:
    load_dotenv(ENV_PATH)
    config = build_config()
    write_config(config)
    state = "已启用" if config["enabled"] else "未启用"
    print(f"账号同步{state}，已写入 {CONFIG_PATH.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
