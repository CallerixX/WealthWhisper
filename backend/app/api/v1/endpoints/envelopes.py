from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from app.core.database import get_db
from app.core.security import get_current_active_user
from app.models.user import User

router = APIRouter()

@router.get("/envelopes")
async def get_envelopes(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Получение списка конвертов пользователя"""
    # Здесь будет логика получения конвертов
    return []

@router.post("/envelopes")
async def create_envelope(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_active_user)
):
    """Создание нового конверта"""
    # Здесь будет логика создания конверта
    return {"message": "Envelope created"}
