"""scripts/excepciones.py — Excepciones declaradas a las reglas del spec (regla 10)."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Excepcion:
    regla: str  # Nombre del test que se exceptúa (ej. "test_sin_memoria_dinamica")
    ruta: str  # Archivo exacto, relativo a la raíz
    motivo: str
    issue: str  # URL del issue donde se resuelve


EXCEPCIONES: tuple[Excepcion, ...] = ()
