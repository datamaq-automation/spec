"""tests/excepciones.py — Excepciones declaradas a las reglas del spec (regla 9)."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Excepcion:
    regla: str
    ruta: str
    motivo: str
    issue: str


EXCEPCIONES: tuple[Excepcion, ...] = (
    Excepcion(
        regla="test_sin_carpetas_vacias",
        ruta="src/domain/",
        motivo="Esqueleto de capa de la plantilla; caduca al agregar el primer bounded context.",
        issue="https://github.com/datamaq-automation/spec/issues/1",
    ),
    Excepcion(
        regla="test_sin_carpetas_vacias",
        ruta="src/application/",
        motivo="Esqueleto de capa de la plantilla; caduca al agregar el primer bounded context.",
        issue="https://github.com/datamaq-automation/spec/issues/1",
    ),
    Excepcion(
        regla="test_sin_carpetas_vacias",
        ruta="src/adapters/",
        motivo="Esqueleto de capa de la plantilla; caduca al agregar el primer bounded context.",
        issue="https://github.com/datamaq-automation/spec/issues/1",
    ),
    Excepcion(
        regla="test_sin_carpetas_vacias",
        ruta="src/infrastructure/fastapi/routers/",
        motivo="Esqueleto de routers de la plantilla; caduca al agregar el primer router.",
        issue="https://github.com/datamaq-automation/spec/issues/1",
    ),
    Excepcion(
        regla="test_sin_carpetas_vacias",
        ruta="tests/integration/",
        motivo="Esqueleto de tests de integración de la plantilla; caduca al agregar el primer test.",
        issue="https://github.com/datamaq-automation/spec/issues/1",
    ),
    Excepcion(
        regla="test_sin_carpetas_vacias",
        ruta="tests/e2e/",
        motivo="Esqueleto de tests E2E de la plantilla; caduca al agregar el primer test.",
        issue="https://github.com/datamaq-automation/spec/issues/1",
    ),
)
