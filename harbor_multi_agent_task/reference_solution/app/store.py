from threading import RLock
from typing import Dict, List, Optional
from uuid import uuid4
from .models import Order, OrderCreate, OrderStatus


class OrderStore:
    def __init__(self) -> None:
        self._orders: Dict[str, Order] = {}
        self._lock = RLock()

    def create_order(self, payload: OrderCreate) -> Order:
        with self._lock:
            order_id = str(uuid4())
            order = Order(
                id=order_id,
                customerName=payload.customerName,
                item=payload.item,
                quantity=payload.quantity,
                status=payload.status,
            )
            self._orders[order_id] = order
            return order

    def list_orders(self) -> List[Order]:
        with self._lock:
            return list(self._orders.values())

    def get_order(self, order_id: str) -> Optional[Order]:
        with self._lock:
            return self._orders.get(order_id)

    def update_status(self, order_id: str, status: OrderStatus) -> Optional[Order]:
        with self._lock:
            order = self._orders.get(order_id)
            if order is None:
                return None
            updated = order.model_copy(update={"status": status})
            self._orders[order_id] = updated
            return updated

    def delete_order(self, order_id: str) -> bool:
        with self._lock:
            if order_id not in self._orders:
                return False
            del self._orders[order_id]
            return True


store = OrderStore()
