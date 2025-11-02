# backend/app/schemas.py

from pydantic import BaseModel
from typing import Optional


# -----------------------------
# Sweet Schemas
# -----------------------------
class SweetBase(BaseModel):
    name: str
    category: str
    price: float
    quantity: int


class SweetCreate(SweetBase):
    """Used when adding a new sweet"""
    pass


class Sweet(SweetBase):
    """Used when returning sweets from the API"""
    id: int

    class Config:
        orm_mode = True


# -----------------------------
# User Schemas
# -----------------------------
class UserBase(BaseModel):
    username: str


class UserCreate(UserBase):
    password: str
    is_admin: Optional[bool] = False


class User(UserBase):
    id: int
    is_admin: bool

    class Config:
        orm_mode = True


# -----------------------------
# Authentication Token Schema
# -----------------------------
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
