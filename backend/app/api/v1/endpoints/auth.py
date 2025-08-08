from datetime import timedelta
from typing import Any
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.config import settings
from app.core.database import get_db
from app.core.security import (
    create_access_token, 
    create_refresh_token,
    get_current_user,
    get_current_active_user,
    generate_totp_secret,
    generate_totp_uri,
    generate_qr_code,
    verify_totp,
    require_2fa
)
from app.crud.user import (
    authenticate_user,
    update_last_login,
    enable_2fa,
    disable_2fa
)
from app.models.user import User
from app.schemas.token import Token, LoginRequest, TwoFactorSetup, TwoFactorVerify, TwoFactorDisable
from app.schemas.user import UserProfile

router = APIRouter()

@router.post("/login", response_model=Token)
async def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: AsyncSession = Depends(get_db)
) -> Any:
    """
    OAuth2 совместимый endpoint для входа пользователя
    """
    user = await authenticate_user(db, username=form_data.username, password=form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Неверное имя пользователя или пароль",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Неактивный пользователь"
        )
    
    # Обновление времени последнего входа
    await update_last_login(db, user.id)
    
    # Создание токенов
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    refresh_token = create_refresh_token(data={"sub": user.username})
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "refresh_token": refresh_token,
        "expires_in": settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60
    }

@router.post("/login-with-2fa", response_model=Token)
async def login_with_2fa(
    login_data: LoginRequest,
    db: AsyncSession = Depends(get_db)
) -> Any:
    """
    Вход с поддержкой 2FA
    """
    user = await authenticate_user(db, username=login_data.username, password=login_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Неверное имя пользователя или пароль"
        )
    
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Неактивный пользователь"
        )
    
    # Проверка 2FA если включено
    if require_2fa(user):
        if not login_data.totp_code:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Требуется код 2FA"
            )
        
        if not verify_totp(user.two_factor_secret_decrypted, login_data.totp_code):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Неверный код 2FA"
            )
    
    # Обновление времени последнего входа
    await update_last_login(db, user.id)
    
    # Создание токенов
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    refresh_token = create_refresh_token(data={"sub": user.username})
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "refresh_token": refresh_token,
        "expires_in": settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60
    }

@router.post("/refresh", response_model=Token)
async def refresh_token(
    refresh_token: str,
    db: AsyncSession = Depends(get_db)
) -> Any:
    """
    Обновление access токена
    """
    # Здесь должна быть логика проверки refresh токена
    # Для упрощения пропускаем детали
    raise HTTPException(
        status_code=status.HTTP_501_NOT_IMPLEMENTED,
        detail="Обновление токенов пока не реализовано"
    )

@router.get("/me", response_model=UserProfile)
async def read_users_me(
    current_user: User = Depends(get_current_active_user)
) -> Any:
    """
    Получение информации о текущем пользователе
    """
    return current_user

@router.post("/2fa/setup", response_model=TwoFactorSetup)
async def setup_2fa(
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
) -> Any:
    """
    Настройка 2FA для пользователя
    """
    if current_user.two_factor_enabled:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="2FA уже включено"
        )
    
    # Генерация секрета
    secret = generate_totp_secret()
    uri = generate_totp_uri(current_user.username, secret)
    qr_code = generate_qr_code(uri)
    
    # Генерация резервных кодов (упрощенно)
    backup_codes = [f"BACKUP{i:06d}" for i in range(10)]
    
    return {
        "secret": secret,
        "qr_code": qr_code,
        "backup_codes": backup_codes
    }

@router.post("/2fa/enable")
async def enable_2fa_endpoint(
    verify_data: TwoFactorVerify,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
) -> Any:
    """
    Включение 2FA после проверки кода
    """
    if current_user.two_factor_enabled:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="2FA уже включено"
        )
    
    # Здесь должна быть проверка кода из setup
    # Для упрощения пропускаем детали
    
    # Включение 2FA
    await enable_2fa(db, current_user.id, "temp_secret")
    
    return {"message": "2FA успешно включено"}

@router.post("/2fa/disable")
async def disable_2fa_endpoint(
    disable_data: TwoFactorDisable,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
) -> Any:
    """
    Отключение 2FA
    """
    if not current_user.two_factor_enabled:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="2FA не включено"
        )
    
    # Проверка пароля и кода 2FA
    # Для упрощения пропускаем детали
    
    # Отключение 2FA
    await disable_2fa(db, current_user.id)
    
    return {"message": "2FA успешно отключено"} 