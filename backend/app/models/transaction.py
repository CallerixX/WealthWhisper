from sqlalchemy import Column, Integer, String, Numeric, DateTime, ForeignKey, Text, Boolean
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base
from app.core.security import encrypt_data, decrypt_data

class Transaction(Base):
    __tablename__ = "transactions"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    envelope_id = Column(Integer, ForeignKey("envelopes.id"), nullable=True)
    
    # Основные данные
    amount = Column(Numeric(10, 2), nullable=False)
    description = Column(String(255), nullable=False)
    category = Column(String(100))
    
    # Тип транзакции
    transaction_type = Column(String(20), default="expense")  # expense, income
    status = Column(String(20), default="confirmed")  # pending, confirmed, rejected
    
    # Обработка скриншотов
    is_from_screenshot = Column(Boolean, default=False)
    screenshot_path = Column(String(500))  # Путь к сохраненному скриншоту
    ocr_text = Column(Text)  # Распознанный текст из скриншота
    confidence_score = Column(Numeric(3, 2))  # Уверенность в распознавании
    
    # Метаданные
    transaction_date = Column(DateTime(timezone=True), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Связи
    user = relationship("User", back_populates="transactions")
    envelope = relationship("Envelope", back_populates="transactions")
    
    def __repr__(self):
        return f"<Transaction(id={self.id}, amount={self.amount}, description='{self.description}')>"
    
    @property
    def is_expense(self) -> bool:
        """Является ли транзакция расходом"""
        return self.transaction_type == "expense"
    
    @property
    def is_income(self) -> bool:
        """Является ли транзакция доходом"""
        return self.transaction_type == "income"
    
    @property
    def is_pending(self) -> bool:
        """Ожидает ли транзакция подтверждения"""
        return self.status == "pending"
    
    @property
    def is_confirmed(self) -> bool:
        """Подтверждена ли транзакция"""
        return self.status == "confirmed"
    
    @property
    def is_rejected(self) -> bool:
        """Отклонена ли транзакция"""
        return self.status == "rejected" 