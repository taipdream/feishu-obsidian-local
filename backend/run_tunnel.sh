#!/bin/bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")" && pwd)"
PORT="${INGEST_PORT:-8787}"

exec cloudflared tunnel --url "http://127.0.0.1:${PORT}"
