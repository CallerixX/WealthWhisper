from sqlalchemy import Column, Integer, String, Numeric, Boolean, DateTime, ForeignKey, Text
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base
from app.core.security import encrypt_data, decrypt_data

class Envelope(Base):
    __tablename__ = "envelopes"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    name = Column(String(100), nullable=False)
    description = Column(Text)
    
    # Бюджет
    budget_amount = Column(Numeric(10, 2), nullable=False)
    spent_amount = Column(Numeric(10, 2), default=0)
    
    # Настройки уведомлений
    notification_threshold = Column(Numeric(5, 2), default=80)  # Процент от бюджета
    notifications_enabled = Column(Boolean, default=True)
    
    # Статус
    is_active = Column(Boolean, default=True)
    color = Column(String(7), default="#3B82F6")  # HEX цвет
    
    # Метаданные
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Связи
    user = relationship("User", back_populates="envelopes")
    transactions = relationship("Transaction", back_populates="envelope", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Envelope(id={self.id}, name='{self.name}', budget={self.budget_amount})>"
    
    @property
    def remaining_amount(self) -> float:
        """Оставшаяся сумма"""
        return float(self.budget_amount - self.spent_amount)
    
    @property
    def spent_percentage(self) -> float:
        """Процент потраченных средств"""
        if self.budget_amount == 0:
            return 0
        return (self.spent_amount / self.budget_amount) * 100
    
    @property
    def is_over_budget(self) -> bool:
        """Превышен ли бюджет"""
        return self.spent_amount > self.budget_amount
    
    @property
    def should_notify(self) -> bool:
        """Нужно ли отправить уведомление"""
        return (
            self.notifications_enabled and 
            self.spent_percentage >= self.notification_threshold and
            not self.is_over_budget
        ) 