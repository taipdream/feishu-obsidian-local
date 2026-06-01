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
cd ..
python3 scripts/bootstrap_local.py --skip-install
cd backend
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

If you already used the root bootstrap script without `--skip-install`, the virtual environment and dependencies are already in place.

## Test

```bash
PYTHONPATH=. .venv/bin/pytest -q
```
