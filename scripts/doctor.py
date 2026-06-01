from __future__ import annotations

import argparse
from pathlib import Path


DEFAULT_VAULT = Path.home() / "Documents" / "InsightVault"
REPO_ROOT = Path(__file__).resolve().parents[1]
BACKEND_DIR = REPO_ROOT / "backend"
ENV_PATH = BACKEND_DIR / ".env"
VENV_PATH = BACKEND_DIR / ".venv"
REQUIRED_ENV_KEYS = [
    "FEISHU_APP_ID",
    "FEISHU_APP_SECRET",
    "FEISHU_VERIFICATION_TOKEN",
    "FEISHU_ENCRYPT_KEY",
    "TAVILY_API_KEY",
    "VAULT_ROOT",
]
REQUIRED_VAULT_DIRS = [
    "00 Inbox",
    "01 Sources",
    "02 Themes",
    "03 Ideas",
    "04 Playbooks",
    "05 Reviews",
    "06 Answers",
    "99 System",
    "Assets",
]


def detect_obsidian_installation(search_roots: list[Path] | None = None) -> Path | None:
    if search_roots is None:
        search_roots = [Path("/Applications"), Path.home() / "Applications"]

    for root in search_roots:
        candidate = root / "Obsidian.app"
        if candidate.exists():
            return candidate
    return None


def parse_env(env_path: Path) -> dict[str, str]:
    if not env_path.exists():
        return {}

    result: dict[str, str] = {}
    for line in env_path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#") or "=" not in stripped:
            continue
        key, value = stripped.split("=", 1)
        result[key.strip()] = value.strip()
    return result


def build_report(vault_path: Path, env_path: Path, venv_path: Path, obsidian_app: Path | None) -> dict:
    env_values = parse_env(env_path)
    missing_vault_dirs = [name for name in REQUIRED_VAULT_DIRS if not (vault_path / name).exists()]
    missing_env_keys = [key for key in REQUIRED_ENV_KEYS if key not in env_values]
    blank_env_keys = [key for key in REQUIRED_ENV_KEYS if env_values.get(key, "") == ""]
    return {
        "obsidian_installed": obsidian_app is not None,
        "obsidian_app": str(obsidian_app) if obsidian_app else "",
        "vault_path": str(vault_path),
        "vault_exists": vault_path.exists(),
        "missing_vault_dirs": missing_vault_dirs,
        "env_path": str(env_path),
        "env_exists": env_path.exists(),
        "missing_env_keys": missing_env_keys,
        "blank_env_keys": blank_env_keys,
        "venv_exists": venv_path.exists(),
    }


def print_report(report: dict) -> None:
    print("Local setup doctor")
    print("==================")
    print(f"Obsidian installed: {'yes' if report['obsidian_installed'] else 'no'}")
    if report["obsidian_app"]:
        print(f"Obsidian app: {report['obsidian_app']}")
    print(f"Vault path: {report['vault_path']}")
    print(f"backend/.env exists: {'yes' if report['env_exists'] else 'no'}")
    print(f"backend/.venv exists: {'yes' if report['venv_exists'] else 'no'}")

    if report["missing_vault_dirs"]:
        print("Missing vault directories:")
        for item in report["missing_vault_dirs"]:
            print(f"- {item}")

    if report["missing_env_keys"]:
        print("Missing env keys:")
        for item in report["missing_env_keys"]:
            print(f"- {item}")

    if report["blank_env_keys"]:
        print("Blank env keys:")
        for item in report["blank_env_keys"]:
            print(f"- {item}")

    healthy = (
        report["obsidian_installed"]
        and report["vault_exists"]
        and not report["missing_vault_dirs"]
        and report["env_exists"]
        and not report["missing_env_keys"]
        and not report["blank_env_keys"]
        and report["venv_exists"]
    )
    print(f"Ready to run: {'yes' if healthy else 'no'}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Check whether the local package is ready to run.")
    parser.add_argument(
        "--vault-path",
        default=str(DEFAULT_VAULT),
        help="Obsidian vault path to validate",
    )
    args = parser.parse_args()

    vault_path = Path(args.vault_path).expanduser().resolve()
    obsidian_app = detect_obsidian_installation()
    report = build_report(vault_path=vault_path, env_path=ENV_PATH, venv_path=VENV_PATH, obsidian_app=obsidian_app)
    print_report(report)

    healthy = (
        report["obsidian_installed"]
        and report["vault_exists"]
        and not report["missing_vault_dirs"]
        and report["env_exists"]
        and not report["missing_env_keys"]
        and not report["blank_env_keys"]
        and report["venv_exists"]
    )
    return 0 if healthy else 1


if __name__ == "__main__":
    raise SystemExit(main())
