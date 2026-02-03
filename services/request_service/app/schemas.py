from pydantic import BaseModel, EmailStr
from typing import Literal
from datetime import datetime

Status = Literal["Open", "In Progress", "Resolved"]
Priority = Literal["Low", "Medium", "High"]
Category = Literal["IT", "Admin", "Facilities"]

class RequestCreate(BaseModel):
    title: str
    category: Category
    description: str
    priority: Priority
    requester_name: str
    requester_email: EmailStr

class RequestOut(BaseModel):
    id: int
    title: str
    category: str
    description: str
    priority: str
    status: str
    requester_name: str
    requester_email: str
    created_at: datetime

class StatusUpdate(BaseModel):
    status: Status
