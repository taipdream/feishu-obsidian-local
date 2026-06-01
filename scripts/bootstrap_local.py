from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[1]
STARTER_VAULT = REPO_ROOT / "starter-vault"
BACKEND_DIR = REPO_ROOT / "backend"
ENV_EXAMPLE = BACKEND_DIR / ".env.example"
ENV_TARGET = BACKEND_DIR / ".env"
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


def init_vault(vault_path: Path) -> None:
    vault_path.mkdir(parents=True, exist_ok=True)
    copy_tree(STARTER_VAULT, vault_path)


def prepare_env(vault_path: Path, force: bool) -> None:
    if ENV_TARGET.exists() and not force:
        return

    content = ENV_EXAMPLE.read_text(encoding="utf-8")
    content = content.replace("$HOME/Documents/InsightVault", str(vault_path))
    ENV_TARGET.write_text(content, encoding="utf-8")


def ensure_venv() -> Path:
    venv_dir = BACKEND_DIR / ".venv"
    if not venv_dir.exists():
        subprocess.run([sys.executable, "-m", "venv", str(venv_dir)], check=True)
    return venv_dir


def install_requirements(venv_dir: Path) -> None:
    pip_path = venv_dir / "bin" / "pip"
    subprocess.run([str(pip_path), "install", "-r", "requirements.txt"], cwd=BACKEND_DIR, check=True)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Bootstrap the local Feishu to Obsidian package for a chosen vault path."
    )
    parser.add_argument(
        "--vault-path",
        default=str(DEFAULT_VAULT),
        help="Destination Obsidian vault path",
    )
    parser.add_argument(
        "--force-env",
        action="store_true",
        help="Overwrite backend/.env if it already exists",
    )
    parser.add_argument(
        "--skip-install",
        action="store_true",
        help="Skip Python dependency installation",
    )
    args = parser.parse_args()

    vault_path = Path(args.vault_path).expanduser().resolve()
    init_vault(vault_path)
    prepare_env(vault_path, force=args.force_env)

    if not args.skip_install:
        venv_dir = ensure_venv()
        install_requirements(venv_dir)

    print(f"Vault ready: {vault_path}")
    print(f"Backend env: {ENV_TARGET}")
    print("Next: open backend/.env and fill your own Feishu and API keys.")
    print("Then run: cd backend && ./run_ws_client.sh")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
