from fastapi import FastAPI
from app.core.database import engine, Base
from app.models import user, client, order, task
from app.api.v1.endpoints import users, clients, orders, stats, tasks

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="CRM BizManager",
    description="CRM система для управления малым бизнесом",
    version="1.0.0"
)

app.include_router(users.router, prefix="/api/v1/users", tags=["users"])
app.include_router(clients.router, prefix="/api/v1/clients", tags=["clients"])
app.include_router(orders.router, prefix="/api/v1/orders", tags=["orders"])
app.include_router(stats.router, prefix="/api/v1/stats", tags=["statistics"])
app.include_router(tasks.router, prefix="/api/v1/tasks", tags=["tasks"])

@app.get("/")
def read_root():
    return {"message": "CRM API is running!", "docs": "/docs"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}