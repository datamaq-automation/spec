"""Tests de scaffolding para scripts/init.sh y scripts/init.ps1 (modo fullstack)."""

import os
import re
import subprocess
from pathlib import Path

import pytest

SPEC_LOCAL_DIR = Path("/home/agustin/proyectos_software/spec")
INIT_SH = SPEC_LOCAL_DIR / "scripts" / "init.sh"
INIT_PS1 = SPEC_LOCAL_DIR / "scripts" / "init.ps1"


def _run_init_sh(*args: str) -> subprocess.CompletedProcess[str]:
    """Ejecuta scripts/init.sh con SPEC_LOCAL_DIR apuntando al repo local."""
    env = os.environ.copy()
    env["SPEC_LOCAL_DIR"] = str(SPEC_LOCAL_DIR)
    return subprocess.run(
        ["bash", str(INIT_SH), *args],
        cwd=str(SPEC_LOCAL_DIR),
        env=env,
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )


def test_init_fullstack_creates_monorepo_and_passes_gauntlet(tmp_path: Path) -> None:
    """init.sh fullstack crea backend/, frontend/, archivos raíz y pasa ambos guanteletes."""
    result = _run_init_sh("fullstack", str(tmp_path))
    assert result.returncode == 0, (
        f"init.sh falló:\nSTDOUT:\n{result.stdout}\nSTDERR:\n{result.stderr}"
    )

    # Subproyectos con sus respectivas especificaciones SRS
    assert (tmp_path / "backend" / "docs" / "srs-spec-backend-fastapi.md").is_file()
    assert (tmp_path / "frontend" / "docs" / "srs-spec-frontend-vue-vite.md").is_file()

    # Archivos en la raíz del monorepo
    assert (tmp_path / ".gitignore").is_file()
    assert (tmp_path / "AGENTS.md").is_file()
    assert (tmp_path / "README.md").is_file()
    ci_sh = tmp_path / "scripts" / "ci.sh"
    assert ci_sh.is_file()
    assert os.access(ci_sh, os.X_OK), "scripts/ci.sh debe tener permiso de ejecución"

    # Guantelete backend
    backend_arch = subprocess.run(
        ["python3", "tests/test_architecture.py"],
        cwd=str(tmp_path / "backend"),
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )
    assert backend_arch.returncode == 0, (
        f"backend/tests/test_architecture.py falló:\n{backend_arch.stdout}\n{backend_arch.stderr}"
    )

    # Guantelete frontend
    frontend_arch = subprocess.run(
        ["node", "scripts/test_architecture.mjs"],
        cwd=str(tmp_path / "frontend"),
        capture_output=True,
        text=True,
        timeout=30,
        check=False,
    )
    assert frontend_arch.returncode == 0, (
        f"frontend/scripts/test_architecture.mjs falló:\n{frontend_arch.stdout}\n{frontend_arch.stderr}"
    )


@pytest.mark.parametrize("existing_subdir", ["backend", "frontend"])
def test_init_fullstack_fails_when_project_already_exists(
    tmp_path: Path, existing_subdir: str
) -> None:
    """init.sh fullstack debe fallar (exit != 0) si backend/ o frontend/ ya existen sin --force ni --upgrade."""
    (tmp_path / existing_subdir / "src").mkdir(parents=True)

    result = _run_init_sh("fullstack", str(tmp_path))
    assert result.returncode != 0, (
        f"Se esperaba exit != 0 cuando existe {existing_subdir}/, pero retornó 0"
    )


def test_init_fullstack_upgrade_updates_validators(tmp_path: Path) -> None:
    """init.sh fullstack --upgrade actualiza validadores en backend/tests/ y frontend/scripts/."""
    init_res = _run_init_sh("fullstack", str(tmp_path))
    assert init_res.returncode == 0, (
        f"Setup inicial falló:\n{init_res.stdout}\n{init_res.stderr}"
    )

    backend_validator = tmp_path / "backend" / "tests" / "test_architecture.py"
    frontend_validator = tmp_path / "frontend" / "scripts" / "test_architecture.mjs"

    backend_validator.write_text("# stale backend validator\n", encoding="utf-8")
    frontend_validator.write_text("// stale frontend validator\n", encoding="utf-8")

    upgrade_res = _run_init_sh("fullstack", str(tmp_path), "--upgrade")
    assert upgrade_res.returncode == 0, (
        f"init.sh --upgrade falló:\nSTDOUT:\n{upgrade_res.stdout}\nSTDERR:\n{upgrade_res.stderr}"
    )

    assert "stale backend validator" not in backend_validator.read_text(
        encoding="utf-8"
    )
    assert "stale frontend validator" not in frontend_validator.read_text(
        encoding="utf-8"
    )
    assert (tmp_path / "backend" / "tests" / "test_god_components.py").is_file()
    assert (tmp_path / "backend" / "tests" / "test_clean_design.py").is_file()
    assert (tmp_path / "frontend" / "scripts" / "test_god_components.mjs").is_file()
    assert (tmp_path / "frontend" / "scripts" / "test_clean_design.mjs").is_file()


def test_init_ps1_supports_fullstack() -> None:
    """scripts/init.ps1 debe incluir 'fullstack' en ValidateSet y lógica para fullstack."""
    content = INIT_PS1.read_text(encoding="utf-8")

    assert re.search(
        r"\[ValidateSet\([^\]]*'fullstack'[^\]]*\)\]",
        content,
    ), "scripts/init.ps1 debe incluir 'fullstack' en [ValidateSet(...)]"

    assert re.search(
        r"\$Type\s*-eq\s*'fullstack'",
        content,
    ), "scripts/init.ps1 debe contener lógica condicional para $Type -eq 'fullstack'"
