from enum import Enum
from pydantic import BaseModel


class OrderStatus(str, Enum):
    PENDING = "PENDING"
    SHIPPED = "SHIPPED"
    DELIVERED = "DELIVERED"


class OrderCreate(BaseModel):
    customerName: str
    item: str
    quantity: int
    status: str = "PENDING"


class OrderStatusUpdate(BaseModel):
    status: str


class Order(BaseModel):
    id: str
    customerName: str
    item: str
    quantity: int
    status: str
