# Backend

Local Feishu ingest service for the clean public package.

## Runtime modes

- recommended: `run_ws_client.sh`
  - Feishu long connection
  - no Cloudflare required
- optional: `run_server.sh`
  - webhook compatibility mode for testing only

## Setup

```bash
cp .env.example .env
python3 -m venv .venv
./.venv/bin/pip install -r requirements.txt
```

Fill in `.env` with your own:

- Feishu credentials
- search API key
- vault path

## Run

```bash
./run_ws_client.sh
```

## Test

```bash
PYTHONPATH=. .venv/bin/pytest -q
```
