from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict


class UserCreate(BaseModel):
    full_name: str
    email: str
    password: str
    occupation: Optional[str] = None
    goals: Optional[str] = None


class UserResponse(BaseModel):
    id: int
    full_name: str
    email: str
    occupation: Optional[str] = None
    goals: Optional[str] = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


class Token(BaseModel):
    access_token: str
    token_type: str


class ActivityCreate(BaseModel):
    title: str
    category: str = "General"
    duration_minutes: int
    notes: Optional[str] = None


class ActivityResponse(BaseModel):
    id: int
    title: str
    category: str
    duration_minutes: int
    notes: Optional[str] = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)