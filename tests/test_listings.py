from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_listings_returns_seed_or_created_rows():
    response = client.get("/api/v1/listings")
    assert response.status_code == 200
    body = response.json()
    assert isinstance(body, list)
    assert len(body) >= 1


def test_get_listing_by_id():
    listed = client.get("/api/v1/listings").json()
    first_id = listed[0]["id"]
    got = client.get(f"/api/v1/listings/{first_id}")
    assert got.status_code == 200
    assert got.json()["id"] == first_id


def test_get_listing_404_for_unknown_id():
    response = client.get("/api/v1/listings/does-not-exist")
    assert response.status_code == 404


def test_create_listing():
    payload = {
        "title": "Honda Civic 2020",
        "description": "Reliable vehicle with low mileage and clean records.",
        "category": "vehicles",
        "location": "Ibadan",
        "price": 12000,
        "currency": "USD",
        "seller_name": "Auto Hub"
    }
    response = client.post("/api/v1/listings", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == payload["title"]
    assert data["category"] == payload["category"]
