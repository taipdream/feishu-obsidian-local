from __future__ import annotations

import argparse
import subprocess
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


def check_backend_runtime(python_path: Path) -> dict[str, str | bool]:
    if not python_path.exists():
        return {
            "python_exists": False,
            "imports_ok": False,
            "runtime_message": f"Backend Python not found: {python_path}",
            "python_path": str(python_path),
        }

    result = subprocess.run(
        [
            str(python_path),
            "-c",
            "import dotenv; import lark_oapi; print('ok')",
        ],
        capture_output=True,
        text=True,
    )
    if result.returncode == 0:
        return {
            "python_exists": True,
            "imports_ok": True,
            "runtime_message": "Backend runtime imports look OK.",
            "python_path": str(python_path),
        }

    message = result.stderr.strip() or result.stdout.strip() or "Unknown import failure"
    return {
        "python_exists": True,
        "imports_ok": False,
        "runtime_message": message,
        "python_path": str(python_path),
    }


def build_report(vault_path: Path, env_path: Path, venv_path: Path, obsidian_app: Path | None) -> dict:
    env_values = parse_env(env_path)
    missing_vault_dirs = [name for name in REQUIRED_VAULT_DIRS if not (vault_path / name).exists()]
    missing_env_keys = [key for key in REQUIRED_ENV_KEYS if key not in env_values]
    blank_env_keys = [key for key in REQUIRED_ENV_KEYS if env_values.get(key, "") == ""]
    python_path = venv_path / "bin" / "python"
    runtime_check = check_backend_runtime(python_path)
    long_connection_ready = (
        obsidian_app is not None
        and vault_path.exists()
        and not missing_vault_dirs
        and env_path.exists()
        and not missing_env_keys
        and not blank_env_keys
        and venv_path.exists()
        and runtime_check["python_exists"]
        and runtime_check["imports_ok"]
    )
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
        "backend_python_path": runtime_check["python_path"],
        "backend_python_exists": runtime_check["python_exists"],
        "runtime_imports_ok": runtime_check["imports_ok"],
        "runtime_message": runtime_check["runtime_message"],
        "long_connection_ready": long_connection_ready,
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
    print(f"Backend Python: {report['backend_python_path']}")
    print(f"Backend runtime imports: {'yes' if report['runtime_imports_ok'] else 'no'}")
    print(f"Runtime detail: {report['runtime_message']}")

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

    print("Feishu long connection checklist:")
    print("- App has bot capability enabled")
    print("- Event subscription includes im.message.receive_v1")
    print("- Event mode is set to 使用长连接接收事件")

    print(f"Ready to run: {'yes' if report['long_connection_ready'] else 'no'}")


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

    return 0 if report["long_connection_ready"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
