"""
Tests for the main FastAPI application
"""
import pytest
from fastapi.testclient import TestClient

from f_postgres.main import create_app

@pytest.fixture
def client():
    """
    Create a test client for the FastAPI application
    """
    app = create_app()
    return TestClient(app)

def test_health_check(client):
    """
    Test the health check endpoint
    """
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy",
        "service": "f_postgres"
    }

def test_startup_shutdown(client):
    """
    Test application startup and shutdown events
    This test mainly ensures the events don't raise exceptions
    """
    app = create_app()
    with TestClient(app) as client:
        response = client.get("/health")
        assert response.status_code == 200