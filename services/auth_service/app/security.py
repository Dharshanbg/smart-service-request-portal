import os
from datetime import datetime, timedelta
from jose import jwt, JWTError

SECRET = os.getenv("JWT_SECRET", "change-this-in-real-project")
ALGO = os.getenv("JWT_ALGORITHM", "HS256")

def create_token(payload: dict, minutes: int = 120) -> str:
    exp = datetime.utcnow() + timedelta(minutes=minutes)
    data = dict(payload)
    data["exp"] = exp
    return jwt.encode(data, SECRET, algorithm=ALGO)

def verify_token(token: str) -> dict:
    try:
        return jwt.decode(token, SECRET, algorithms=[ALGO])
    except JWTError:
        raise ValueError("Invalid token")
