"""tests/unit/test_settings.py — La configuración insegura no arranca fuera de desarrollo."""

from __future__ import annotations

from pathlib import Path

import pytest
from pydantic import ValidationError

from src.infrastructure.settings.config import Settings
from tests.test_architecture import find_project_root

CLAVE_REAL = "k7Qz" * 8


@pytest.fixture(autouse=True)
def _sin_configuracion_externa(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Aísla la prueba del .env y de las variables de quien la ejecuta."""
    monkeypatch.chdir(tmp_path)
    for nombre in Settings.model_fields:
        monkeypatch.delenv(nombre, raising=False)


def _clave_de_ejemplo() -> str:
    for linea in (find_project_root() / ".env.example").read_text(encoding="utf-8").splitlines():
        if linea.startswith("SECRET_KEY="):
            return linea.partition("=")[2]
    raise AssertionError("falta SECRET_KEY en .env.example")


@pytest.mark.parametrize("entorno", ["production", "staging", "prod"])
@pytest.mark.parametrize("clave", [None, "", "   ", _clave_de_ejemplo()])
def test_no_arranca_sin_clave_real(
    monkeypatch: pytest.MonkeyPatch, entorno: str, clave: str | None
) -> None:
    """Falta la clave, está vacía o conserva el valor de .env.example."""
    monkeypatch.setenv("ENVIRONMENT", entorno)
    if clave is not None:
        monkeypatch.setenv("SECRET_KEY", clave)
    with pytest.raises(ValidationError, match="SECRET_KEY"):
        Settings()


def test_sin_environment_se_asume_produccion() -> None:
    """Olvidar ENVIRONMENT en el servidor no desactiva el control."""
    with pytest.raises(ValidationError, match="SECRET_KEY"):
        Settings()


def test_arranca_con_clave_real(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("ENVIRONMENT", "production")
    monkeypatch.setenv("SECRET_KEY", CLAVE_REAL)
    assert Settings().SECRET_KEY == CLAVE_REAL


@pytest.mark.parametrize("entorno", ["development", "test"])
def test_desarrollo_acepta_la_clave_de_ejemplo(
    monkeypatch: pytest.MonkeyPatch, entorno: str
) -> None:
    monkeypatch.setenv("ENVIRONMENT", entorno)
    monkeypatch.setenv("SECRET_KEY", _clave_de_ejemplo())
    assert Settings().ENVIRONMENT == entorno


def test_el_error_no_muestra_secretos(monkeypatch: pytest.MonkeyPatch) -> None:
    """El error de arranque termina en los logs: nombra la clave, no los valores."""
    monkeypatch.setenv("ENVIRONMENT", "production")
    monkeypatch.setenv("DATABASE_URL", "mysql://usuario:claveprivada@servidor/base")
    with pytest.raises(ValidationError) as error:
        Settings()
    assert "claveprivada" not in str(error.value)
