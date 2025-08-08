from fastapi import APIRouter

from app.api.v1.endpoints import auth, users, envelopes, transactions

api_router = APIRouter()

# Подключение роутеров
api_router.include_router(auth.router, prefix="/auth", tags=["authentication"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(envelopes.router, prefix="/envelopes", tags=["envelopes"])
api_router.include_router(transactions.router, prefix="/transactions", tags=["transactions"]) 