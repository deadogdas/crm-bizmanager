from pydantic import BaseModel
from typing import Dict

class StatsResponse(BaseModel):
    total_users: int
    total_clients: int
    total_orders: int
    total_tasks: int
    total_amount: float
    orders_by_status: Dict[str, int]
    tasks_by_status: Dict[str, int]
    
    class Config:
        from_attributes = True