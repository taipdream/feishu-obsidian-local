#!/bin/bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"

cd "$ROOT"

if [ -f ".env" ]; then
  set -a
  . ".env"
  set +a
fi

if [ ! -x "$ROOT/.venv/bin/python" ]; then
  echo "Cannot start backend server."
  echo
  echo "Missing backend Python at: $ROOT/.venv/bin/python"
  echo "Run: python3 scripts/bootstrap_local.py --wizard"
  echo "Then run: python3 scripts/doctor.py"
  exit 1
fi

"$ROOT/.venv/bin/python" "$ROOT/startup_guard.py" --mode server

exec "$ROOT/.venv/bin/python" -m uvicorn server:app --host 127.0.0.1 --port "${INGEST_PORT:-8787}"
