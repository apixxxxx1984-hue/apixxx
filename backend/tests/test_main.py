from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_generate_mock():
    payload = {
        "product_name": "Cool Sneakers",
        "category": "Shoes",
        "selling_points": ["lightweight", "durable"],
        "image_url": None
    }
    r = client.post("/api/generate", json=payload)
    assert r.status_code == 200
    body = r.json()
    assert body["success"] is True
    assert "data" in body
    data = body["data"]
    assert "taglines" in data and isinstance(data["taglines"], list)
    assert len(data["taglines"]) == 3
    assert "design_suggestions" in data
