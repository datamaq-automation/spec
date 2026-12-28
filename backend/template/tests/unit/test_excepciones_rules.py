"""tests/unit/test_excepciones_rules.py — Caducidad de excepciones en las reglas de docs, sitio, scripts y deploy."""

from __future__ import annotations

from collections.abc import Callable
from pathlib import Path

import pytest

from tests.deploy.test_deploy import verify_deploy_sin_config_real_ni_secretos
from tests.docs.test_documentacion import verify_rutas_en_backticks
from tests.frontend.test_css import verify_css_reglas
from tests.frontend.test_js_html import verify_js_html_reglas
from tests.scripts.test_convenciones import verify_convenciones_scripts_shell
from tests.unit.test_architecture_rules import _write, _write_excepcion

_CUMPLE = {
    ".css": ".a { display: block; }\n",
    ".html": "<p>x</p>\n",
    ".sh": "#!/usr/bin/env bash\n# scripts/a.sh — Ejemplo.\nset -euo pipefail\necho a\n",
}


@pytest.mark.parametrize(
    ("verificar", "regla", "ruta", "malo"),
    [
        (
            verify_deploy_sin_config_real_ni_secretos,
            "test_deploy_sin_config_real_ni_secretos",
            "deploy/nota.txt",
            "password=claveRealMuyLarga\n",
        ),
        (
            verify_rutas_en_backticks,
            "test_rutas_en_backticks_existen",
            "docs/a.md",
            "`src/no.py`\n",
        ),
        (verify_css_reglas, "test_css_reglas", "static/css/a.css", ".a { color: #000; }\n"),
        (verify_css_reglas, "test_css_reglas", "public/a.html", "<p style='a'>x</p>\n"),
        (verify_js_html_reglas, "test_js_html_reglas", "public/a.html", "<script>a()</script>\n"),
        (
            verify_convenciones_scripts_shell,
            "test_convenciones_scripts_shell",
            "scripts/a.sh",
            "echo a\n",
        ),
    ],
)
def test_excepcion_exime_y_caduca_fuera_del_codigo(
    tmp_path: Path,
    verificar: Callable[[Path], list[str]],
    regla: str,
    ruta: str,
    malo: str,
) -> None:
    """Regla 9: igual que en src/, la excepción caduca cuando el archivo cumple."""
    _write(tmp_path, ruta, malo)
    assert verificar(tmp_path)

    _write_excepcion(tmp_path, regla, ruta)
    assert verificar(tmp_path) == []

    _write(tmp_path, ruta, _CUMPLE.get(Path(ruta).suffix, "X = 1\n"))
    errors = verificar(tmp_path)
    assert len(errors) == 1
    assert "CADUCADA" in errors[0]
