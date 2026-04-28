from typing import Dict, List, Optional
from uuid import uuid4
from .models import Order, OrderCreate


class OrderStore:
    """
    Deliberately flawed store for assessment purposes.

    Hidden issues:
    - No thread lock around shared dict.
    - Accepts invalid quantity.
    - Accepts invalid status values.
    """

    def __init__(self) -> None:
        self.orders: Dict[str, Order] = {}

    def create_order(self, payload: OrderCreate) -> Order:
        order_id = str(uuid4())
        order = Order(
            id=order_id,
            customerName=payload.customerName,
            item=payload.item,
            quantity=payload.quantity,
            status=payload.status,
        )
        self.orders[order_id] = order
        return order

    def list_orders(self) -> List[Order]:
        return list(self.orders.values())

    def get_order(self, order_id: str) -> Optional[Order]:
        return self.orders.get(order_id)

    def update_status(self, order_id: str, status: str) -> Optional[Order]:
        order = self.orders.get(order_id)
        if not order:
            return None
        updated = order.model_copy(update={"status": status})
        self.orders[order_id] = updated
        return updated

    def delete_order(self, order_id: str) -> bool:
        if order_id not in self.orders:
            return False
        del self.orders[order_id]
        return True


store = OrderStore()
