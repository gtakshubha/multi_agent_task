from enum import Enum
from pydantic import BaseModel, Field


class OrderStatus(str, Enum):
    PENDING = "PENDING"
    SHIPPED = "SHIPPED"
    DELIVERED = "DELIVERED"


class OrderCreate(BaseModel):
    customerName: str = Field(min_length=1)
    item: str = Field(min_length=1)
    quantity: int = Field(gt=0)
    status: OrderStatus = OrderStatus.PENDING


class OrderStatusUpdate(BaseModel):
    status: OrderStatus


class Order(BaseModel):
    id: str
    customerName: str
    item: str
    quantity: int
    status: OrderStatus
