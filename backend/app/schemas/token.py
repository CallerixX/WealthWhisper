from pydantic import BaseModel
from typing import Optional

class Token(BaseModel):
    access_token: str
    token_type: str
    refresh_token: Optional[str] = None
    expires_in: int

class TokenData(BaseModel):
    username: Optional[str] = None

class TokenRefresh(BaseModel):
    refresh_token: str

class LoginRequest(BaseModel):
    username: str
    password: str
    totp_code: Optional[str] = None

class TwoFactorSetup(BaseModel):
    secret: str
    qr_code: str
    backup_codes: list[str]

class TwoFactorVerify(BaseModel):
    totp_code: str

class TwoFactorDisable(BaseModel):
    password: str
    totp_code: str 