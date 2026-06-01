from __future__ import annotations

import importlib.util
import subprocess
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPTS_DIR = REPO_ROOT / "scripts"


def load_module(module_name: str, filename: str):
    module_path = SCRIPTS_DIR / filename
    spec = importlib.util.spec_from_file_location(module_name, module_path)
    module = importlib.util.module_from_spec(spec)
    assert spec is not None
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def test_bootstrap_prepare_env_rewrites_default_vault_path(tmp_path):
    bootstrap_local = load_module("bootstrap_local", "bootstrap_local.py")
    env_example = tmp_path / ".env.example"
    env_target = tmp_path / ".env"
    env_example.write_text(
        "VAULT_ROOT=$HOME/Documents/InsightVault\nINBOX_DIR=$HOME/Documents/InsightVault/00 Inbox\n",
        encoding="utf-8",
    )

    bootstrap_local.ENV_EXAMPLE = env_example
    bootstrap_local.ENV_TARGET = env_target

    vault_path = tmp_path / "MyVault"
    bootstrap_local.prepare_env(vault_path, force=True)

    written = env_target.read_text(encoding="utf-8")
    assert str(vault_path) in written
    assert "$HOME/Documents/InsightVault" not in written


def test_bootstrap_detects_obsidian_in_known_paths(tmp_path):
    bootstrap_local = load_module("bootstrap_local", "bootstrap_local.py")
    app_dir = tmp_path / "Applications"
    app_dir.mkdir()
    (app_dir / "Obsidian.app").mkdir()

    found = bootstrap_local.detect_obsidian_installation(search_roots=[app_dir])
    assert found == app_dir / "Obsidian.app"


def test_doctor_reports_missing_vault_dirs_and_env_keys(tmp_path):
    doctor = load_module("doctor", "doctor.py")
    vault_path = tmp_path / "vault"
    vault_path.mkdir()
    (vault_path / "00 Inbox").mkdir()

    env_path = tmp_path / ".env"
    env_path.write_text("FEISHU_APP_ID=\nVAULT_ROOT=/tmp/example\n", encoding="utf-8")

    report = doctor.build_report(
        vault_path=vault_path,
        env_path=env_path,
        venv_path=tmp_path / ".venv",
        obsidian_app=None,
    )

    assert report["obsidian_installed"] is False
    assert "01 Sources" in report["missing_vault_dirs"]
    assert "FEISHU_APP_SECRET" in report["missing_env_keys"]
    assert "FEISHU_APP_ID" in report["blank_env_keys"]
    assert report["venv_exists"] is False


def test_doctor_reports_healthy_state(tmp_path):
    doctor = load_module("doctor", "doctor.py")
    vault_path = tmp_path / "vault"
    for rel in doctor.REQUIRED_VAULT_DIRS:
        (vault_path / rel).mkdir(parents=True, exist_ok=True)

    env_path = tmp_path / ".env"
    env_path.write_text(
        "\n".join(
            [
                "FEISHU_APP_ID=cli_x",
                "FEISHU_APP_SECRET=secret",
                "FEISHU_VERIFICATION_TOKEN=token",
                "FEISHU_ENCRYPT_KEY=encrypt",
                "TAVILY_API_KEY=tvly_x",
                f"VAULT_ROOT={vault_path}",
            ]
        )
        + "\n",
        encoding="utf-8",
    )

    venv_path = tmp_path / ".venv"
    venv_path.mkdir()
    obsidian_app = tmp_path / "Obsidian.app"
    obsidian_app.mkdir()

    report = doctor.build_report(
        vault_path=vault_path,
        env_path=env_path,
        venv_path=venv_path,
        obsidian_app=obsidian_app,
    )

    assert report["obsidian_installed"] is True
    assert report["missing_vault_dirs"] == []
    assert report["missing_env_keys"] == []
    assert report["blank_env_keys"] == []
    assert report["venv_exists"] is True


def test_doctor_runtime_check_reports_missing_python(tmp_path):
    doctor = load_module("doctor_runtime_missing_python", "doctor.py")
    result = doctor.check_backend_runtime(tmp_path / "missing-python")

    assert result["python_exists"] is False
    assert result["imports_ok"] is False
    assert "not found" in result["runtime_message"].lower()


def test_doctor_runtime_check_reports_import_success(monkeypatch, tmp_path):
    doctor = load_module("doctor_runtime_success", "doctor.py")
    python_path = tmp_path / "python"
    python_path.write_text("", encoding="utf-8")

    def fake_run(*args, **kwargs):
        return subprocess.CompletedProcess(args[0], 0, "", "")

    monkeypatch.setattr(doctor.subprocess, "run", fake_run)

    result = doctor.check_backend_runtime(python_path)

    assert result["python_exists"] is True
    assert result["imports_ok"] is True
    assert "ok" in result["runtime_message"].lower()


def test_doctor_report_marks_long_connection_ready_when_all_checks_pass(monkeypatch, tmp_path):
    doctor = load_module("doctor_report_with_runtime", "doctor.py")
    vault_path = tmp_path / "vault"
    for rel in doctor.REQUIRED_VAULT_DIRS:
        (vault_path / rel).mkdir(parents=True, exist_ok=True)

    env_path = tmp_path / ".env"
    env_path.write_text(
        "\n".join(
            [
                "FEISHU_APP_ID=cli_x",
                "FEISHU_APP_SECRET=secret",
                "FEISHU_VERIFICATION_TOKEN=token",
                "FEISHU_ENCRYPT_KEY=encrypt",
                "TAVILY_API_KEY=tvly_x",
                f"VAULT_ROOT={vault_path}",
            ]
        )
        + "\n",
        encoding="utf-8",
    )

    venv_path = tmp_path / ".venv"
    (venv_path / "bin").mkdir(parents=True, exist_ok=True)
    python_path = venv_path / "bin" / "python"
    python_path.write_text("", encoding="utf-8")
    obsidian_app = tmp_path / "Obsidian.app"
    obsidian_app.mkdir()

    monkeypatch.setattr(
        doctor,
        "check_backend_runtime",
        lambda path: {
            "python_exists": True,
            "imports_ok": True,
            "runtime_message": "Backend runtime imports look OK.",
            "python_path": str(path),
        },
    )

    report = doctor.build_report(
        vault_path=vault_path,
        env_path=env_path,
        venv_path=venv_path,
        obsidian_app=obsidian_app,
    )

    assert report["long_connection_ready"] is True
    assert report["runtime_imports_ok"] is True
