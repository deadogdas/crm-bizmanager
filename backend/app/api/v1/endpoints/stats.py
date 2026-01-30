from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.stats import StatsResponse
from app.crud import stats as crud_stats

router = APIRouter()

@router.get("/", response_model=StatsResponse)
def get_statistics(db: Session = Depends(get_db)):
    """
    Получить общую статистику системы:
    - Количество пользователей
    - Количество клиентов
    - Количество заказов
    - Общая сумма заказов
    - Распределение заказов по статусам
    """
    return crud_stats.get_stats(db)