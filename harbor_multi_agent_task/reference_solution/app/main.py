from fastapi import Depends, FastAPI, HTTPException, status
from .auth import require_api_key
from .models import Order, OrderCreate, OrderStatusUpdate
from .store import store

app = FastAPI(title="Harbor Order Service Reference Solution")


@app.post("/orders", response_model=Order)
def create_order(payload: OrderCreate):
    return store.create_order(payload)


@app.get("/orders", response_model=list[Order])
def get_orders():
    return store.list_orders()


@app.get("/orders/{order_id}", response_model=Order)
def get_order(order_id: str):
    order = store.get_order(order_id)
    if order is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order not found")
    return order


@app.put("/orders/{order_id}", response_model=Order)
def update_order_status(order_id: str, payload: OrderStatusUpdate):
    order = store.update_status(order_id, payload.status)
    if order is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order not found")
    return order


@app.delete("/orders/{order_id}")
def delete_order(order_id: str, _: None = Depends(require_api_key)):
    deleted = store.delete_order(order_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Order not found")
    return {"deleted": True, "id": order_id}
