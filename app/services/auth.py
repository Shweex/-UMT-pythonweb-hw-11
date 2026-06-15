from datetime import datetime, timedelta, timezone

from jose import JWTError, jwt
from passlib.context import CryptContext

from app.config import get_settings

settings = get_settings()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(subject: str) -> str:
    expire = datetime.now(timezone.utc) + timedelta(seconds=settings.auth_jwt_access_expiration_seconds)
    payload = {"sub": subject, "exp": expire}
    return jwt.encode(payload, settings.auth_jwt_secret, algorithm=settings.auth_jwt_algorithm)


def decode_access_token(token: str) -> str | None:
    try:
        payload = jwt.decode(token, settings.auth_jwt_secret, algorithms=[settings.auth_jwt_algorithm])
        return payload.get("sub")
    except JWTError:
        return None


def create_email_verification_token(email: str) -> str:
    expire = datetime.now(timezone.utc) + timedelta(seconds=settings.mail_jwt_expiration_seconds)
    payload = {"sub": email, "exp": expire, "type": "email_verification"}
    return jwt.encode(payload, settings.mail_jwt_secret, algorithm=settings.auth_jwt_algorithm)


def decode_email_verification_token(token: str) -> str | None:
    try:
        payload = jwt.decode(token, settings.mail_jwt_secret, algorithms=[settings.auth_jwt_algorithm])
        if payload.get("type") != "email_verification":
            return None
        return payload.get("sub")
    except JWTError:
        return None
