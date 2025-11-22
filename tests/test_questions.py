from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_create_question():
    response = client.post("/questions/", json={"text": "Test question"})
    assert response.status_code == 200
    data = response.json()
    assert data["text"] == "Test question"
    assert "id" in data