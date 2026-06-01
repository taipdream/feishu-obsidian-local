#!/bin/bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"

cd "$ROOT"

if [ -f ".env" ]; then
  set -a
  . ".env"
  set +a
fi

exec "$ROOT/.venv/bin/python" "$ROOT/ws_client.py"
