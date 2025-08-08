from cryptography.fernet import Fernet
from app.core.config import settings

# Шифрование данных
cipher_suite = Fernet(settings.ENCRYPTION_KEY.encode())

def encrypt_data(data: str) -> str:
    """Шифрование данных"""
    return cipher_suite.encrypt(data.encode()).decode()

def decrypt_data(encrypted_data: str) -> str:
    """Расшифровка данных"""
    return cipher_suite.decrypt(encrypted_data.encode()).decode()
