# Release Checklist

## Repository hygiene

- [ ] Confirm `backend/.env` does not exist
- [ ] Confirm `.venv/` is not tracked
- [ ] Confirm no personal vault notes are included
- [ ] Confirm no real API keys appear in tracked files
- [ ] Confirm no local logs or debug payloads contain private data

## Product sanity

- [ ] Run `python3 scripts/init_vault.py --vault-path /tmp/insight-vault-smoke`
- [ ] Run `python3 scripts/prepare_env.py --vault-path /tmp/insight-vault-smoke --force`
- [ ] Run backend tests from `backend/`
- [ ] Verify README setup steps are still accurate

## Feishu setup docs

- [ ] Confirm the docs still describe long connection as the default mode
- [ ] Confirm required subscribed events are documented
- [ ] Confirm users are told to fill their own credentials only

## GitHub publish

- [ ] Review `LICENSE`
- [ ] Review `CHANGELOG.md`
- [ ] Add repository description and topics on GitHub
- [ ] Create first tag or release after final smoke test
