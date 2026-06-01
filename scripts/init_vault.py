from __future__ import annotations

import argparse
import shutil
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
STARTER_VAULT = REPO_ROOT / "starter-vault"
DEFAULT_VAULT = Path.home() / "Documents" / "InsightVault"


def copy_tree(src: Path, dest: Path) -> None:
    for item in src.iterdir():
        target = dest / item.name
        if item.is_dir():
            target.mkdir(parents=True, exist_ok=True)
            copy_tree(item, target)
            continue
        if not target.exists():
            shutil.copy2(item, target)


def main() -> int:
    parser = argparse.ArgumentParser(description="Initialize the clean starter Obsidian vault.")
    parser.add_argument(
        "--vault-path",
        default=str(DEFAULT_VAULT),
        help="Destination Obsidian vault path",
    )
    args = parser.parse_args()

    vault_path = Path(args.vault_path).expanduser().resolve()
    vault_path.mkdir(parents=True, exist_ok=True)
    copy_tree(STARTER_VAULT, vault_path)
    print(vault_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
