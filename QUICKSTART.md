# Quick Start

This is the shortest install path for a friend on macOS.

## Before you start

Make sure you already have:

- Obsidian installed
- Python 3.9 or newer
- a Feishu app with bot capability
- your own API keys

## 1. Clone the repository

```bash
git clone https://github.com/taipdream/feishu-obsidian-local.git
cd feishu-obsidian-local
```

## 2. Run the setup wizard

```bash
python3 scripts/bootstrap_local.py --wizard
```

Or double-click `setup.command`.

This will:

- create a vault at `~/Documents/InsightVault` by default
- copy the starter folders and templates
- create `backend/.env`
- create `backend/.venv`
- install backend dependencies

## 3. Fill your own keys

Open `backend/.env` and fill:

- `FEISHU_APP_ID`
- `FEISHU_APP_SECRET`
- `FEISHU_VERIFICATION_TOKEN`
- `FEISHU_ENCRYPT_KEY`
- `TAVILY_API_KEY`

## 4. Set Feishu to long connection mode

In the Feishu developer console:

- enable bot capability
- subscribe to `im.message.receive_v1`
- switch event mode to `使用长连接接收事件`

## 5. Run the doctor

```bash
python3 scripts/doctor.py
```

If the doctor says `Ready to run: yes`, continue.

## 6. Start the local client

```bash
cd backend
./run_ws_client.sh
```

If anything is still missing, the startup script exits with a short fix list instead of a Python traceback.

## What will be saved

- forwarded links and screenshots: saved into the vault
- normal chat: stays in Feishu by default
- `#save`: force-save a text message
- `#idea`: create an idea flow
- `#asksave`: save a question and its answer

## If you need more detail

See:

- `FIRST_RUN.md`
- `README.md`
