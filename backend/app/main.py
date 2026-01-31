from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.openapi.utils import get_openapi
from app.core.database import engine, Base
from app.models import user, client, order, task
from app.api.v1.endpoints import users, clients, orders, stats, tasks, auth


app = FastAPI(
    title="CRM BizManager",
    description="CRM система для управления малым бизнесом",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://localhost:5173",
        "http://localhost:8080", 
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema
    
    openapi_schema = get_openapi(
        title=app.title,
        version=app.version,
        description=app.description,
        routes=app.routes,
    )
    
    openapi_schema["components"]["securitySchemes"] = {
        "bearerAuth": {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT"
        }
    }
    
    for path in openapi_schema["paths"]:
        for method in openapi_schema["paths"][path]:
            if method != "parameters":
                if "/auth/" not in path:
                    if method in ["post", "put", "delete"]:
                        openapi_schema["paths"][path][method]["security"] = [{"bearerAuth": []}]
    
    app.openapi_schema = openapi_schema
    return app.openapi_schema

app.openapi = custom_openapi

app.include_router(auth.router, prefix="/api/v1/auth", tags=["authentication"])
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