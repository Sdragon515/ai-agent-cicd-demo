from fastapi.testclient import TestClient
from app import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_analyze_text_valid():
    response = client.post("/analyze", json={"text": "Hello AI Coding Agent"})
    assert response.status_code == 200
    data = response.json()
    assert data["word_count"] == 4
    assert data["char_count"] == 21


def test_analyze_text_empty():
    response = client.post("/analyze", json={"text": "   "})
    assert response.status_code == 400
