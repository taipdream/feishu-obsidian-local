#!/bin/bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"

cd "$ROOT"

if [ -f ".env" ]; then
  set -a
  . ".env"
  set +a
fi

exec "$ROOT/.venv/bin/python" -m uvicorn server:app --host 127.0.0.1 --port "${INGEST_PORT:-8787}"
