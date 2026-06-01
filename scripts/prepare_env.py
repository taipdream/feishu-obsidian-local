from __future__ import annotations

import argparse
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
ENV_EXAMPLE = REPO_ROOT / "backend" / ".env.example"
ENV_TARGET = REPO_ROOT / "backend" / ".env"
DEFAULT_VAULT = Path.home() / "Documents" / "InsightVault"


def main() -> int:
    parser = argparse.ArgumentParser(description="Create backend/.env for a chosen vault path.")
    parser.add_argument(
        "--vault-path",
        default=str(DEFAULT_VAULT),
        help="Obsidian vault path",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite backend/.env if it already exists",
    )
    args = parser.parse_args()

    if ENV_TARGET.exists() and not args.force:
        raise SystemExit("backend/.env already exists. Use --force to overwrite it.")

    vault_path = Path(args.vault_path).expanduser().resolve()
    content = ENV_EXAMPLE.read_text(encoding="utf-8")
    content = content.replace("$HOME/Documents/InsightVault", str(vault_path))
    ENV_TARGET.write_text(content, encoding="utf-8")
    print(ENV_TARGET)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
