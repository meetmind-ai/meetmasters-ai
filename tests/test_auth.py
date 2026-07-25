import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200


def test_register_user() -> None:
    response = client.post(
        "/api/v1/auth/register",
        json={"name": "Test", "email": "test@example.com", "password": "secret1234", "workspace_name": "Test Workspace"},
    )
    assert response.status_code in {200, 201}
