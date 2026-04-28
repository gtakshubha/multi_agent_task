from fastapi.testclient import TestClient
from artifacts.app.main import app

client = TestClient(app)


def test_create_and_fetch_order_happy_path():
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
    order = response.json()
    assert order["customerName"] == "Asha"

    fetch_response = client.get(f"/orders/{order['id']}")
    assert fetch_response.status_code == 200
    assert fetch_response.json()["id"] == order["id"]


def test_update_status_happy_path():
    response = client.post(
        "/orders",
        json={
            "customerName": "Rahul",
            "item": "Pen",
            "quantity": 5,
            "status": "PENDING",
        },
    )
    order_id = response.json()["id"]

    update_response = client.put(f"/orders/{order_id}", json={"status": "SHIPPED"})
    assert update_response.status_code == 200
    assert update_response.json()["status"] == "SHIPPED"
