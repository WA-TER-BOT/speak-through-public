#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

if command -v python3 >/dev/null 2>&1; then
  PYTHON_BIN=python3
elif command -v python >/dev/null 2>&1; then
  PYTHON_BIN=python
else
  echo "未找到 Python。请先安装 Python 3.9 或更高版本。" >&2
  exit 1
fi

exec "$PYTHON_BIN" "$ROOT/scripts/start.py" "$@"
