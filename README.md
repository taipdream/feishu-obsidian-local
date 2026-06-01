# Feishu Obsidian Local

Local-first Feishu to Obsidian knowledge capture system for macOS.

If you just want the shortest install path, start here:

- `QUICKSTART.md`

This repository is a clean, shareable package extracted from a personal setup. It contains:

- a local backend service for Feishu long connection
- a starter Obsidian vault structure
- setup scripts
- tests

It does not contain:

- personal vault content
- real API keys
- real Feishu app credentials
- local runtime caches or logs

## What it does

- receive forwarded content from Feishu
- classify and store content into an Obsidian vault
- reply in Feishu
- keep normal chat in Feishu by default
- persist forwarded links, screenshots, and explicit save actions into the vault

## Current product shape

This repository is the clean backend-plus-starter-vault version.

It is suitable for:

- personal local deployment
- sharing with friends
- publishing to GitHub as a clean installable project

It is not yet the full packaged `menu bar app + Obsidian plugin + background binary` product described in the product spec.

## Requirements

- macOS
- Obsidian installed separately
- Python 3.9+
- a Feishu app with bot capability
- your own API keys

## Quick start

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd feishu-obsidian-local
```

### 2. Run the local bootstrap script

Fastest path:

```bash
python3 scripts/bootstrap_local.py
```

Interactive wizard:

```bash
python3 scripts/bootstrap_local.py --wizard
```

This will:

- create the default vault at `~/Documents/InsightVault`
- copy the starter folders and templates
- create `backend/.env`
- create `backend/.venv`
- install backend requirements

If you want a custom vault path:

```bash
python3 scripts/bootstrap_local.py --vault-path "$HOME/Documents/MyInsightVault"
```

You can also double-click `setup.command` in Finder. It runs the wizard mode.

### 3. Open your personal configuration

Edit `backend/.env` and provide:

- `FEISHU_APP_ID`
- `FEISHU_APP_SECRET`
- `FEISHU_VERIFICATION_TOKEN`
- `FEISHU_ENCRYPT_KEY`
- `TAVILY_API_KEY`
- `VAULT_ROOT`

### 4. Open the created vault in Obsidian

The starter structure includes:

- `00 Inbox`
- `01 Sources`
- `02 Themes`
- `03 Ideas`
- `04 Playbooks`
- `05 Reviews`
- `06 Answers`
- `99 System`
- `Assets`

### 5. Configure Feishu event mode

Use Feishu long connection as the default mode:

- open your Feishu developer console
- enable bot capability
- keep `im.message.receive_v1` subscribed
- switch event subscription mode to `使用长连接接收事件`

More detail:

- `starter-vault/99 System/Guides/feishu-bot-setup.md`

### 6. Run the doctor

```bash
python3 scripts/doctor.py
```

This checks:

- whether Obsidian is installed
- whether the vault structure exists
- whether required env keys are present
- whether the backend virtual environment exists
- whether the backend runtime can import its Feishu dependencies
- whether the local setup is ready for Feishu long connection

### 7. Run the local client

```bash
cd backend
./run_ws_client.sh
```

The startup script now performs its own preflight check. If setup is incomplete, it exits with a short actionable message instead of a Python traceback.

From this point:

- forwarded content goes to the vault
- normal chat stays in Feishu unless explicitly saved

## Repository layout

- `backend/`
  - Feishu client, parsers, routing, note generation, tests
- `starter-vault/`
  - clean Obsidian vault skeleton
- `scripts/`
  - local setup helpers

## First run guide

See:

- `FIRST_RUN.md`

## Persistence rules

- normal chat, follow-up questions, confirmations:
  - stay in Feishu by default
  - do not persist automatically
- forwarded links and screenshots:
  - persist by default
- `#save`:
  - force-save a text message into the vault
- `#idea`:
  - create an idea flow
- `#asksave`:
  - save a question and its answer into `06 Answers`

## Test

```bash
cd backend
PYTHONPATH=. .venv/bin/pytest -q
```

## Publish checklist

Before pushing this repository to GitHub:

- confirm `backend/.env` does not exist
- confirm no `.venv/` is tracked
- confirm no personal vault content is included
- confirm no local logs or event dumps contain private data

See also:

- `RELEASE_CHECKLIST.md`
- `CHANGELOG.md`

## License

This repository currently uses the `MIT` license.

## Roadmap

The next product step is a packaged local app with:

- a macOS menu bar shell
- a local packaged backend
- an Obsidian plugin for status and controls
