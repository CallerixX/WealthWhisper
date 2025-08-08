from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, update
from sqlalchemy.orm import selectinload
from typing import Optional, List
from datetime import datetime

from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate
from app.core.security import get_password_hash, verify_password

async def get_user(db: AsyncSession, user_id: int) -> Optional[User]:
    """Получение пользователя по ID"""
    result = await db.execute(
        select(User).where(User.id == user_id)
    )
    return result.scalar_one_or_none()

async def get_user_by_username(db: AsyncSession, username: str) -> Optional[User]:
    """Получение пользователя по имени пользователя"""
    result = await db.execute(
        select(User).where(User.username == username)
    )
    return result.scalar_one_or_none()

async def get_user_by_email(db: AsyncSession, email: str) -> Optional[User]:
    """Получение пользователя по email"""
    result = await db.execute(
        select(User).where(User.email == email)
    )
    return result.scalar_one_or_none()

async def get_users(
    db: AsyncSession, 
    skip: int = 0, 
    limit: int = 100
) -> List[User]:
    """Получение списка пользователей"""
    result = await db.execute(
        select(User)
        .offset(skip)
        .limit(limit)
    )
    return result.scalars().all()

async def create_user(db: AsyncSession, user_create: UserCreate) -> User:
    """Создание нового пользователя"""
    hashed_password = get_password_hash(user_create.password)
    
    db_user = User(
        username=user_create.username,
        email=user_create.email,
        hashed_password=hashed_password,
        full_name=user_create.full_name,
    )
    
    db.add(db_user)
    await db.commit()
    await db.refresh(db_user)
    return db_user

async def update_user(
    db: AsyncSession, 
    user_id: int, 
    user_update: UserUpdate
) -> Optional[User]:
    """Обновление пользователя"""
    update_data = user_update.dict(exclude_unset=True)
    
    if "password" in update_data:
        update_data["hashed_password"] = get_password_hash(update_data.pop("password"))
    
    result = await db.execute(
        update(User)
        .where(User.id == user_id)
        .values(**update_data)
    )
    await db.commit()
    
    return await get_user(db, user_id)

async def authenticate_user(db: AsyncSession, username: str, password: str) -> Optional[User]:
    """Аутентификация пользователя"""
    user = await get_user_by_username(db, username=username)
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user

async def update_last_login(db: AsyncSession, user_id: int) -> None:
    """Обновление времени последнего входа"""
    await db.execute(
        update(User)
        .where(User.id == user_id)
        .values(last_login=datetime.utcnow())
    )
    await db.commit()

async def enable_2fa(db: AsyncSession, user_id: int, secret: str) -> Optional[User]:
    """Включение 2FA для пользователя"""
    user = await get_user(db, user_id)
    if user:
        user.two_factor_enabled = True
        user.two_factor_secret_decrypted = secret
        await db.commit()
        await db.refresh(user)
    return user

async def disable_2fa(db: AsyncSession, user_id: int) -> Optional[User]:
    """Отключение 2FA для пользователя"""
    user = await get_user(db, user_id)
    if user:
        user.two_factor_enabled = False
        user.two_factor_secret = None
        await db.commit()
        await db.refresh(user)
    return user 