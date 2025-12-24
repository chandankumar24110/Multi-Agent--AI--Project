
from system_a.api.routes import app
from fastapi.testclient import TestClient

client = TestClient(app)

def test_home_page():
    response = client.get("/")
    assert response.status_code == 200
    assert "Multi-Agent Research Assistant" in response.text

def test_query_endpoint():
    response = client.post("/query", json={"query": "2+2"})
    assert response.status_code == 200
    assert "answer" in response.json()
