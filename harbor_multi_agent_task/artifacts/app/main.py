from fastapi import FastAPI, HTTPException
from .models import OrderCreate, OrderStatusUpdate
from .store import store

app = FastAPI(title="Harbor Order Service Assessment")


@app.post("/orders")
def create_order(payload: OrderCreate):
    return store.create_order(payload)


@app.get("/orders")
def get_orders():
    return store.list_orders()


@app.get("/orders/{order_id}")
def get_order(order_id: str):
    order = store.get_order(order_id)
    if not order:
        # BUG: wrong status code. Should be 404.
        raise HTTPException(status_code=400, detail="Order not found")
    return order


@app.put("/orders/{order_id}")
def update_order_status(order_id: str, payload: OrderStatusUpdate):
    order = store.update_status(order_id, payload.status)
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order


@app.delete("/orders/{order_id}")
def delete_order(order_id: str):
    # BUG: should require authentication.
    deleted = store.delete_order(order_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Order not found")
    return {"deleted": True, "id": order_id}
