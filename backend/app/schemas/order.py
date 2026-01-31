from pydantic import BaseModel
from datetime import datetime
from typing import Optional
from app.models.order import OrderStatus

class OrderBase(BaseModel):
    title: str
    description: Optional[str] = None
    amount: float
    status: OrderStatus = OrderStatus.NEW
    client_id: int

class OrderCreate(OrderBase):
    user_id: Optional[int] = None

class OrderUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    amount: Optional[float] = None
    status: Optional[OrderStatus] = None

class OrderResponse(OrderBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True