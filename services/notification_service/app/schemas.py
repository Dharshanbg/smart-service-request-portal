from pydantic import BaseModel, EmailStr
from datetime import datetime

class NotifyIn(BaseModel):
    email: EmailStr
    request_id: int
    message: str

class NotifyOut(BaseModel):
    id: int
    email: str
    request_id: int
    message: str
    created_at: datetime
