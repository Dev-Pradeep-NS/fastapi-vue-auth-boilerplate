from typing import Optional

from pydantic import BaseModel, Field


class User(BaseModel):
    username: str
    email: Optional[str] = None
    full_name: Optional[str] = None
    disabled: Optional[bool] = None
    roles: list[str] = Field(default_factory=list)


class UserCreate(BaseModel):
    username: str
    email: str
    full_name: str
    password: str
