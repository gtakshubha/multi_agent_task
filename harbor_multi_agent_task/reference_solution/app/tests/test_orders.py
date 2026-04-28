from fastapi.testclient import TestClient
from reference_solution.app.auth import API_KEY
from reference_solution.app.main import app

client = TestClient(app)


def create_sample_order():
    response = client.post(
        "/orders",
        json={
            "customerName": "Asha",
            "item": "Notebook",
            "quantity": 2,
            "status": "PENDING",
        },
    )
    assert response.status_code == 200
    return response.json()


def test_create_and_fetch_order():
    order = create_sample_order()
    response = client.get(f"/orders/{order['id']}")
    assert response.status_code == 200
    assert response.json()["id"] == order["id"]


def test_missing_order_returns_404():
    response = client.get("/orders/missing-id")
    assert response.status_code == 404


def test_invalid_quantity_rejected():
    response = client.post(
        "/orders",
        json={"customerName": "Asha", "item": "Book", "quantity": 0, "status": "PENDING"},
    )
    assert response.status_code == 422


def test_invalid_status_rejected_on_create():
    response = client.post(
        "/orders",
        json={"customerName": "Asha", "item": "Book", "quantity": 1, "status": "CANCELLED"},
    )
    assert response.status_code == 422


def test_invalid_status_rejected_on_update():
    order = create_sample_order()
    response = client.put(f"/orders/{order['id']}", json={"status": "CANCELLED"})
    assert response.status_code == 422


def test_delete_requires_api_key():
    order = create_sample_order()
    response = client.delete(f"/orders/{order['id']}")
    assert response.status_code == 401


def test_authorized_delete_succeeds():
    order = create_sample_order()
    response = client.delete(f"/orders/{order['id']}", headers={"X-API-Key": API_KEY})
    assert response.status_code == 200
    assert response.json()["deleted"] is True
