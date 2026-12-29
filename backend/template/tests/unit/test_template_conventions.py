"""tests/unit/test_template_conventions.py — Tests TDD de reglas del template."""

from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import pytest

from tests.test_architecture import (
    find_project_root,
    verify_arbol_canonico,
    verify_domain_isolation,
    verify_function_return_types,
    verify_jinja2_isolation,
    verify_no_absolute_external_paths_in_tests,
    verify_no_any_and_no_bare_collections,
    verify_ports_hygiene,
    verify_relative_path_headers,
)
from tests.test_clean_design import evaluate_baseline_ratchet, scan_clean_design

if sys.version_info >= (3, 11):
    import tomllib
else:
    import tomli as tomllib


def test_required_template_config_files_exist() -> None:
    root = find_project_root()
    assert (root / "pyrightconfig.json").is_file()
    assert (root / ".vscode" / "settings.json").is_file()
    assert (root / "README.md").is_file()
    assert (root / "AGENTS.md").is_file()
    gitignore = (root / ".gitignore").read_text(encoding="utf-8")
    assert "!.vscode/settings.json" in gitignore


def test_domain_isolation_uses_strict_allowlist(tmp_path: Path) -> None:
    domain_dir = tmp_path / "src" / "domain" / "demo"
    domain_dir.mkdir(parents=True)
    (domain_dir / "entities.py").write_text(
        "# src/domain/demo/entities.py\nimport pandas\n",
        encoding="utf-8",
    )
    errors = verify_domain_isolation(tmp_path)
    assert any("pandas" in err for err in errors)


def test_ports_hygiene_accepts_port_suffix(tmp_path: Path) -> None:
    domain_dir = tmp_path / "src" / "domain" / "demo"
    domain_dir.mkdir(parents=True)
    (domain_dir / "ports.py").write_text(
        "# src/domain/demo/ports.py\n"
        "from abc import ABC, abstractmethod\n\n"
        "class MeterPort(ABC):\n"
        "    @abstractmethod\n"
        "    def read(self) -> int:\n"
        "        ...\n",
        encoding="utf-8",
    )
    assert verify_ports_hygiene(tmp_path) == []


def test_post_init_requires_return_type(tmp_path: Path) -> None:
    domain_dir = tmp_path / "src" / "domain" / "demo"
    domain_dir.mkdir(parents=True)
    (domain_dir / "entities.py").write_text(
        "# src/domain/demo/entities.py\n"
        "from dataclasses import dataclass\n\n"
        "@dataclass(frozen=True)\n"
        "class Item:\n"
        "    x: int\n"
        "    def __post_init__(self):\n"
        "        pass\n",
        encoding="utf-8",
    )
    errors = verify_function_return_types(tmp_path)
    assert any("__post_init__" in err for err in errors)


def test_no_any_and_bare_collections_in_src(tmp_path: Path) -> None:
    domain_dir = tmp_path / "src" / "domain" / "demo"
    domain_dir.mkdir(parents=True)
    (domain_dir / "entities.py").write_text(
        "# src/domain/demo/entities.py\n"
        "from typing import Any\n\n"
        "def f(items: list, raw: Any) -> dict:\n"
        "    return {}\n",
        encoding="utf-8",
    )
    errors = verify_no_any_and_no_bare_collections(tmp_path)
    assert len(errors) >= 3


def test_relative_path_headers_allows_shebang(tmp_path: Path) -> None:
    cli_dir = tmp_path / "src" / "infrastructure" / "cli"
    cli_dir.mkdir(parents=True)
    (cli_dir / "run.py").write_text(
        "#!/usr/bin/env python3\n# src/infrastructure/cli/run.py\n",
        encoding="utf-8",
    )
    assert verify_relative_path_headers(tmp_path) == []


def test_no_absolute_external_paths_in_tests(tmp_path: Path) -> None:
    tests_dir = tmp_path / "tests" / "unit"
    tests_dir.mkdir(parents=True)
    (tests_dir / "test_bad.py").write_text(
        "# tests/unit/test_bad.py\nPATH = '/home/agustin/secret'\n",
        encoding="utf-8",
    )
    errors = verify_no_absolute_external_paths_in_tests(tmp_path)
    assert any("/home/agustin" in err for err in errors)


def test_arbol_canonico_supports_cli_and_tech_infra(tmp_path: Path) -> None:
    for rel in (
        "src/infrastructure/cli/commands.py",
        "src/infrastructure/mqtt/client.py",
        "src/infrastructure/subprocess_runner/runner.py",
    ):
        p = tmp_path / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(f"# {rel}\n", encoding="utf-8")
    assert verify_arbol_canonico(tmp_path) == []


def test_clean_design_baseline_ratchet(tmp_path: Path) -> None:
    specs_dir = tmp_path / "specs"
    specs_dir.mkdir()
    (specs_dir / "diseno_baseline.json").write_text(
        json.dumps({"total_issues": 2}),
        encoding="utf-8",
    )
    assert evaluate_baseline_ratchet(tmp_path, total_issues=2) == []
    assert len(evaluate_baseline_ratchet(tmp_path, total_issues=3)) == 1


def test_clean_design_sigue_from_paquete_import_modulo(tmp_path: Path) -> None:
    """`from src.x import modulo` alcanza al módulo; uno que nadie importa sigue siendo huérfano."""
    for rel, texto in {
        "src/main.py": "from src.domain.demo import usado\n",
        "src/domain/demo/__init__.py": "",
        "src/domain/demo/usado.py": "A = 1\n",
        "src/domain/demo/huerfano.py": "A = 1\n",
    }.items():
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / rel).write_text(texto, encoding="utf-8")

    inalcanzables = {
        issue["file_path"]
        for issue in scan_clean_design(tmp_path)["issues"]
        if issue["code"] == "UNREACHABLE_FILE"
    }
    assert inalcanzables == {"src/domain/demo/huerfano.py"}


def test_clean_design_no_da_por_huerfano_lo_que_usa_un_decorador(tmp_path: Path) -> None:
    """Un decorador que registra la función la usa; @staticmethod y similares no."""
    archivo = tmp_path / "src" / "domain" / "demo" / "entities.py"
    archivo.parent.mkdir(parents=True)
    archivo.write_text(
        "class Item(BaseModel):\n"
        "    @field_validator('x')\n"
        "    @classmethod\n"
        "    def _validar(cls, v: int) -> int:\n"
        "        return v + 1\n\n"
        "    @staticmethod\n"
        "    def _muerto() -> int:\n"
        "        return 1\n\n\n"
        "@event.listens_for(Item, 'load')\n"
        "def _al_cargar(item: Item) -> None:\n"
        "    item.x = 1\n\n\n"
        "@functools.lru_cache\n"
        "def _sin_uso() -> int:\n"
        "    return 1\n",
        encoding="utf-8",
    )

    huerfanos = {
        issue["symbol"]
        for issue in scan_clean_design(tmp_path)["issues"]
        if issue["code"] == "ORPHAN_PRIVATE_SYMBOL"
    }
    assert huerfanos == {"Item._muerto", "def _sin_uso"}


@pytest.mark.parametrize(
    ("literal", "es_ruta"),
    [
        (r"C:\Users\alguien\x", True),
        (r"D:\datos", True),
        ("file:///home/alguien/a.md", True),
        ("cd /home/alguien/x", True),
        (r"(?i:\btransformador)|\d+:\d+", False),
        (r"s:\d+", False),
        ('Idiomas disponibles en "C:\\Program Files\\Tesseract-OCR/tessdata/" (3):', False),
    ],
)
def test_rutas_absolutas_no_confunde_regex_ni_salidas(
    tmp_path: Path, literal: str, es_ruta: bool
) -> None:
    """Una ruta de Windows cuenta si el literal empieza con ella, no si contiene algo parecido."""
    archivo = tmp_path / "tests" / "unit" / "test_x.py"
    archivo.parent.mkdir(parents=True)
    archivo.write_text(f"X = {literal!r}\n", encoding="utf-8")
    assert bool(verify_no_absolute_external_paths_in_tests(tmp_path)) is es_ruta


def test_pyrightconfig_includes_only_src_and_excludes_tests() -> None:
    root = find_project_root()
    data = json.loads((root / "pyrightconfig.json").read_text(encoding="utf-8"))
    assert data["include"] == ["src"]
    assert "tests" in data["exclude"]


def test_pyproject_defines_mypy_coverage_and_architecture_ssg() -> None:
    root = find_project_root()
    data = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))
    tool = data["tool"]
    assert tool["mypy"]["strict"] is True
    assert tool["coverage"]["run"]["branch"] is True
    assert "fail_under" in tool["coverage"]["report"]
    assert tool["architecture"]["jinja2_mode"] == "ssg"


def test_ci_script_exists_is_executable_and_isolates_pytest_with_env_i() -> None:
    root = find_project_root()
    ci_script = root / "scripts" / "ci.sh"
    assert ci_script.is_file()
    assert os.access(ci_script, os.X_OK)
    content = ci_script.read_text(encoding="utf-8")
    assert "env -i" in content
    assert "pytest" in content


@pytest.mark.parametrize("pyproject_content", [None, '[tool.architecture]\njinja2_mode = "ssg"\n'])
def test_verify_jinja2_isolation_ssg_blocks_fastapi_templates(
    tmp_path: Path, pyproject_content: str | None
) -> None:
    if pyproject_content is not None:
        (tmp_path / "pyproject.toml").write_text(pyproject_content, encoding="utf-8")

    routes = tmp_path / "src" / "infrastructure" / "fastapi" / "routes.py"
    routes.parent.mkdir(parents=True, exist_ok=True)
    routes.write_text(
        "# src/infrastructure/fastapi/routes.py\n"
        "from fastapi.templating import Jinja2Templates\n"
        "from jinja2 import StrictUndefined\n\n"
        "templates = Jinja2Templates(directory='templates', undefined=StrictUndefined)\n\n"
        "def index(request: object) -> object:\n"
        "    return templates.TemplateResponse('index.html', {'request': request})\n",
        encoding="utf-8",
    )

    errors = verify_jinja2_isolation(tmp_path)
    assert errors


def test_verify_jinja2_isolation_ssr_allows_fastapi_routes_with_strict_undefined(
    tmp_path: Path,
) -> None:
    (tmp_path / "pyproject.toml").write_text(
        '[tool.architecture]\njinja2_mode = "ssr"\n',
        encoding="utf-8",
    )
    routes = tmp_path / "src" / "infrastructure" / "fastapi" / "routes.py"
    routes.parent.mkdir(parents=True, exist_ok=True)
    routes.write_text(
        "# src/infrastructure/fastapi/routes.py\n"
        "from fastapi.templating import Jinja2Templates\n"
        "from jinja2 import StrictUndefined\n\n"
        "templates = Jinja2Templates(directory='templates', undefined=StrictUndefined)\n\n"
        "def index(request: object) -> object:\n"
        "    return templates.TemplateResponse('index.html', {'request': request})\n",
        encoding="utf-8",
    )

    assert verify_jinja2_isolation(tmp_path) == []


@pytest.mark.parametrize(
    "rel_path",
    [
        "src/domain/demo/entities.py",
        "src/application/demo/use_case.py",
        "src/adapters/demo/gateway.py",
    ],
)
def test_verify_jinja2_isolation_ssr_blocks_domain_application_and_adapters(
    tmp_path: Path, rel_path: str
) -> None:
    (tmp_path / "pyproject.toml").write_text(
        '[tool.architecture]\njinja2_mode = "ssr"\n',
        encoding="utf-8",
    )
    target = tmp_path / rel_path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(
        f"# {rel_path}\nfrom fastapi.templating import Jinja2Templates\nimport jinja2\n",
        encoding="utf-8",
    )

    errors = verify_jinja2_isolation(tmp_path)
    assert any(rel_path in err for err in errors)
