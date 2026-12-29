"""tests/unit/test_health_endpoint.py — Prueba unitaria canónica de endpoint."""

from __future__ import annotations

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from fastapi.testclient import TestClient


def test_health_endpoint_returns_ok(sync_client: TestClient) -> None:
    response = sync_client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"
    assert "environment" in data
