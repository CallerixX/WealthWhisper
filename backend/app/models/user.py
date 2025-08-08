from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.core.database import Base
from app.core.encryption import encrypt_data, decrypt_data

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    email = Column(String(100), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    full_name = Column(String(100))
    is_active = Column(Boolean, default=True)
    is_superuser = Column(Boolean, default=False)
    
    # 2FA
    two_factor_enabled = Column(Boolean, default=False)
    two_factor_secret = Column(String(32))  # Зашифрованный секрет
    
    # Метаданные
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    last_login = Column(DateTime(timezone=True))
    
    # Связи
    envelopes = relationship("Envelope", back_populates="user", cascade="all, delete-orphan")
    transactions = relationship("Transaction", back_populates="user", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<User(id={self.id}, username='{self.username}', email='{self.email}')>"
    
    @property
    def two_factor_secret_decrypted(self) -> str:
        """Расшифрованный секрет 2FA"""
        if self.two_factor_secret:
            return decrypt_data(self.two_factor_secret)
        return None
    
    @two_factor_secret_decrypted.setter
    def two_factor_secret_decrypted(self, value: str):
        """Установка зашифрованного секрета 2FA"""
        if value:
            self.two_factor_secret = encrypt_data(value)
        else:
            self.two_factor_secret = None 