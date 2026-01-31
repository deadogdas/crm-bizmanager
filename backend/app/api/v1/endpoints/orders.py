from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.core.dependencies import get_current_user
from app.models.user import User
from app.core.database import get_db
from app.schemas.order import OrderCreate, OrderResponse, OrderUpdate
from app.crud import order as crud_order
from app.crud import client as crud_client

router = APIRouter()

@router.post("/", response_model=OrderResponse, status_code=status.HTTP_201_CREATED)
def create_order(
    order: OrderCreate, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    client = crud_client.get_client_by_id(db, client_id=order.client_id)
    if not client:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Клиент не найден"
        )
    
    order_data = order.model_dump()
    order_data["user_id"] = current_user.id
    
    from app.schemas.order import OrderCreate as OrderCreateFull
    order_full = OrderCreateFull(**order_data)
    
    return crud_order.create_order(db=db, order=order_full)

@router.get("/", response_model=List[OrderResponse])
def read_orders(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    orders = crud_order.get_orders(db, skip=skip, limit=limit)
    return orders

@router.get("/client/{client_id}", response_model=List[OrderResponse])
def read_orders_by_client(client_id: int, db: Session = Depends(get_db)):
    orders = crud_order.get_orders_by_client(db, client_id=client_id)
    return orders

@router.get("/{order_id}", response_model=OrderResponse)
def read_order(order_id: int, db: Session = Depends(get_db)):
    db_order = crud_order.get_order_by_id(db, order_id=order_id)
    if db_order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Заказ не найден"
        )
    return db_order

@router.put("/{order_id}", response_model=OrderResponse)
def update_order(
    order_id: int, 
    order: OrderUpdate, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    db_order = crud_order.update_order(db, order_id=order_id, order=order)
    if db_order is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Заказ не найден"
        )
    return db_order

@router.delete("/{order_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_order(
    order_id: int, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    success = crud_order.delete_order(db, order_id=order_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Заказ не найден"
        )