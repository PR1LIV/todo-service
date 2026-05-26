from pydantic import BaseModel, Field
from typing import Optional


class TodoCreate(BaseModel):
    title: str
    description: Optional[str] = None
    priority: int = Field(
        ge=1,
        le=5
    )


class TodoResponse(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    priority: int
    completed: bool


class TodoUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    priority: Optional[int] = Field(
        default=None,
        ge=1,
        le=5
    )
    completed: Optional[bool] = None