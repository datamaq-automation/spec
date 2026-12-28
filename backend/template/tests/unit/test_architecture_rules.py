"""tests/unit/test_architecture_rules.py — Pruebas unitarias para las nuevas reglas del Guantelete."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

import pytest

from tests.test_architecture import (
    verify_application_and_adapters_layers,
    verify_arbol_canonico,
    verify_excepciones_validas,
    verify_jinja2_isolation,
    verify_no_any_and_no_bare_collections,
    verify_no_unparseable_files,
    verify_ports_hygiene,
    verify_sin_carpetas_vacias,
)


def _write(base: Path, rel: str, content: str = "") -> None:
    target = base / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")


def _write_excepcion(base: Path, regla: str, ruta: str) -> None:
    """Declara una única excepción en tests/excepciones.py."""
    _write(
        base,
        "tests/excepciones.py",
        "from dataclasses import dataclass\n"
        "@dataclass(frozen=True)\n"
        "class Excepcion:\n"
        "    regla: str\n"
        "    ruta: str\n"
        "    motivo: str\n"
        "    issue: str\n"
        "EXCEPCIONES = (\n"
        f"    Excepcion({regla!r}, {ruta!r}, 'deuda', 'https://github.com/org/repo/issues/1'),\n"
        ")\n",
    )


def test_regla_5_bloquea_salto_de_capa_en_routers_y_cli(tmp_path: Path) -> None:
    """Routers y CLI no pueden importar src.domain.*.services directamente."""
    _write(
        tmp_path,
        "src/infrastructure/fastapi/routers/api.py",
        "from src.domain.asistente.services.hmm import ClasificadorHMM\n",
    )
    _write(
        tmp_path,
        "src/infrastructure/cli/tarea.py",
        "from src.domain.asistente.services.clustering import kmeans\n",
    )
    _write(
        tmp_path,
        "src/infrastructure/composicion/asistente.py",
        "from src.domain.asistente.services.hmm import ClasificadorHMM\n",
    )

    errors = verify_application_and_adapters_layers(tmp_path)
    assert len(errors) == 2
    assert any("routers/api.py" in e for e in errors)
    assert any("cli/tarea.py" in e for e in errors)


def test_ports_hygiene_detecta_dataclass_y_sufijo_faltante(tmp_path: Path) -> None:
    """ports.py solo permite Protocol/ABC terminados en Repository o Gateway."""
    _write(
        tmp_path,
        "src/domain/ventas/ports.py",
        "from dataclasses import dataclass\n"
        "from typing import Protocol\n"
        "@dataclass\n"
        "class ItemDto:\n"
        "    id: str\n"
        "class CanalChatwoot(Protocol):\n"
        "    pass\n"
        "class VentasRepository(Protocol):\n"
        "    pass\n",
    )

    errors = verify_ports_hygiene(tmp_path)
    assert any("ItemDto" in e and "Protocol/ABC" in e for e in errors)
    assert any("CanalChatwoot" in e and "Repository" in e for e in errors)
    assert not any("VentasRepository" in e for e in errors)


def test_jinja2_isolation_bloquea_imports_y_html_literal(tmp_path: Path) -> None:
    """Regla 10: Jinja2 solo en plantillas/, sin TemplateResponse ni HTML literal."""
    _write(tmp_path, "src/infrastructure/plantillas/entorno.py", "import jinja2\n")
    _write(tmp_path, "src/adapters/correo/gateways/smtp.py", "import jinja2\n")
    _write(
        tmp_path,
        "src/infrastructure/fastapi/routers/web.py",
        "from fastapi.templating import Jinja2Templates\nHTML = '<!DOCTYPE html><html></html>'\n",
    )

    errors = verify_jinja2_isolation(tmp_path)
    assert any("smtp.py" in e for e in errors)
    assert any("Jinja2Templates" in e or "fastapi.templating" in e for e in errors)
    assert any("HTML LITERAL VIOLADO" in e for e in errors)
    assert not any("entorno.py" in e for e in errors)


def test_regla_9_arbol_excepciones_y_caducidad(tmp_path: Path) -> None:
    """Regla 9: valida excepciones, detecta archivos fuera del árbol y caduca excepciones sin uso."""
    _write(tmp_path, "src/main.py", "")
    _write(tmp_path, "src/extra/fuera.py", "")
    _write(tmp_path, "tests/test_dummy.py", "def test_arbol_canonico():\n    pass\n")
    _write(
        tmp_path,
        "tests/excepciones.py",
        "from dataclasses import dataclass\n"
        "@dataclass(frozen=True)\n"
        "class Excepcion:\n"
        "    regla: str\n"
        "    ruta: str\n"
        "    motivo: str\n"
        "    issue: str\n"
        "EXCEPCIONES = (\n"
        "    Excepcion('test_arbol_canonico', 'src/extra/fuera.py', 'deuda', 'https://github.com/org/repo/issues/1'),\n"
        ")\n",
    )

    assert verify_excepciones_validas(tmp_path) == []
    assert verify_arbol_canonico(tmp_path) == []

    # Al borrar el archivo exento, la excepción caduca
    (tmp_path / "src/extra/fuera.py").unlink()
    expired = verify_arbol_canonico(tmp_path)
    assert any("CADUCADA" in e for e in expired)


def test_sin_carpetas_vacias_detecta_gitkeep_y_solo_init(tmp_path: Path) -> None:
    """Regla 9: prohíbe .gitkeep y paquetes con solo __init__.py."""
    _write(tmp_path, "src/domain/__init__.py", "")
    _write(tmp_path, "src/adapters/.gitkeep", "")

    errors = verify_sin_carpetas_vacias(tmp_path)
    assert any("src/domain/" in e for e in errors)
    assert any(".gitkeep" in e for e in errors)


@pytest.mark.parametrize(
    ("verificar", "regla", "ruta", "malo"),
    [
        (
            verify_ports_hygiene,
            "test_ports_hygiene",
            "src/domain/x/ports.py",
            "class A:\n    pass\n",
        ),
        (
            verify_jinja2_isolation,
            "test_jinja2_isolation",
            "src/adapters/x/gateways/a.py",
            "import jinja2\n",
        ),
        (
            verify_no_any_and_no_bare_collections,
            "test_no_any_and_no_bare_collections",
            "src/domain/x/entities.py",
            "def f(a: list) -> None: ...\n",
        ),
    ],
)
def test_excepcion_exime_y_caduca_cuando_la_ruta_ya_cumple(
    tmp_path: Path,
    verificar: Callable[[Path], list[str]],
    regla: str,
    ruta: str,
    malo: str,
) -> None:
    """Regla 9: la excepción exime mientras hay violación y caduca cuando el archivo cumple."""
    _write(tmp_path, ruta, malo)
    assert verificar(tmp_path)

    _write_excepcion(tmp_path, regla, ruta)
    assert verificar(tmp_path) == []

    _write(tmp_path, ruta, "X = 1\n")
    errors = verificar(tmp_path)
    assert len(errors) == 1
    assert "CADUCADA" in errors[0]


def test_archivo_con_sintaxis_rota_falla(tmp_path: Path) -> None:
    """Un archivo que no se puede analizar no pasa por omisión."""
    _write(tmp_path, "src/domain/x/entities.py", "import pandas\ndef (\n")
    _write(tmp_path, "tests/unit/test_x.py", "X = 1\n")

    errors = verify_no_unparseable_files(tmp_path)
    assert len(errors) == 1
    assert "src/domain/x/entities.py" in errors[0]
