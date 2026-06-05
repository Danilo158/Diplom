from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class TaskCreate(BaseModel):

    title: str
    description: Optional[str]
    deadline: datetime
    priority: str
    assignee_id: int

class TaskOut(BaseModel):
    id: int
    title: str
    status: str
    parent_id: Optional[int]

    class Config:
        orm_mode = True

class UserCreate(BaseModel):
    email: str
    password: str

    full_name: str
    department: str

    role: str = "employee"

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

