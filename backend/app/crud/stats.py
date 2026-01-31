from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.user import User
from app.models.client import Client
from app.models.order import Order, OrderStatus
from app.models.task import Task, TaskStatus as TaskStatusEnum

def get_stats(db: Session):
    total_users = db.query(User).count()
    total_clients = db.query(Client).count()
    total_orders = db.query(Order).count()
    total_tasks = db.query(Task).count()
    
    total_amount = db.query(func.sum(Order.amount)).scalar() or 0.0
    
    orders_by_status = {}
    for status in OrderStatus:
        count = db.query(Order).filter(Order.status == status).count()
        orders_by_status[status.value] = count
    
    tasks_by_status = {}
    for status in TaskStatusEnum:
        count = db.query(Task).filter(Task.status == status).count()
        tasks_by_status[status.value] = count
    
    return {
        "total_users": total_users,
        "total_clients": total_clients,
        "total_orders": total_orders,
        "total_tasks": total_tasks,
        "total_amount": round(total_amount, 2),
        "orders_by_status": orders_by_status,
        "tasks_by_status": tasks_by_status
    }