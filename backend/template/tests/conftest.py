"""tests/conftest.py — Fixtures estándar para Pytest (FastAPI + Clean Architecture)."""

from __future__ import annotations

import os
from collections.abc import AsyncGenerator, Generator
from typing import Any

import pytest

# Antes de importar la app: sin esto, Settings asume producción y exige claves reales.
os.environ.setdefault("ENVIRONMENT", "test")

try:
    from fastapi.testclient import TestClient
    from httpx import ASGITransport, AsyncClient

    from src.main import app  # type: ignore[attr-defined]
except (ImportError, AttributeError):
    TestClient = None  # type: ignore[assignment,misc]
    ASGITransport = None  # type: ignore[assignment,misc]
    AsyncClient = None  # type: ignore[assignment,misc]
    app = None  # type: ignore[assignment]


@pytest.fixture
def sync_client() -> Generator[Any, None, None]:
    if TestClient is None or app is None:
        pytest.skip("Dependencias o entrypoint FastAPI (app) no disponibles.")
    with TestClient(app) as client:
        yield client


@pytest.fixture
async def async_client() -> AsyncGenerator[Any, None]:
    if AsyncClient is None or ASGITransport is None or app is None:
        pytest.skip("Dependencias o entrypoint FastAPI (app) no disponibles.")
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        yield client
