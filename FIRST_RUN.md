# First Run

This repository is meant to be set up locally on macOS with Obsidian already installed.

If you want the shortest possible setup path, read `QUICKSTART.md` first.

## Fastest setup

From the repository root:

```bash
python3 scripts/bootstrap_local.py
```

Or double-click `setup.command` in Finder. The Finder entry now opens the interactive setup wizard.

This does four things:

1. creates the default vault at `~/Documents/InsightVault`
2. copies the starter folders, templates, and guides into that vault
3. creates `backend/.env` from `.env.example`
4. creates `backend/.venv` and installs backend dependencies

## If you want a custom vault path

```bash
python3 scripts/bootstrap_local.py --vault-path "$HOME/Documents/MyInsightVault"
```

## After the script finishes

1. Open `backend/.env`
2. Fill in your own:
   - `FEISHU_APP_ID`
   - `FEISHU_APP_SECRET`
   - `FEISHU_VERIFICATION_TOKEN`
   - `FEISHU_ENCRYPT_KEY`
   - `TAVILY_API_KEY`
3. Open the created vault in Obsidian
4. In Feishu developer console:
   - enable bot capability
   - keep `im.message.receive_v1` subscribed
   - use long connection mode
5. Run the doctor:

```bash
python3 scripts/doctor.py
```

The doctor will tell you whether:

- Obsidian is installed
- the vault folders are complete
- the required Feishu keys are filled
- the backend runtime can load its Feishu dependencies
- the local setup is ready for long connection

6. Start the local backend:

```bash
cd backend
./run_ws_client.sh
```

If something is still missing, the startup script exits with a short checklist instead of a raw Python error.

## What happens after setup

- normal chat stays in Feishu
- forwarded links and screenshots are stored into the vault
- `#save`, `#idea`, and `#asksave` still work as explicit commands

## If the script should rebuild the backend env file

```bash
python3 scripts/bootstrap_local.py --force-env
```
