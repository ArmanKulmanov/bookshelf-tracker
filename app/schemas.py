from typing import Literal, Optional
from pydantic import BaseModel, ConfigDict, Field


BookStatus = Literal["planned", "reading", "completed"]


class BookBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    author: str = Field(..., min_length=1, max_length=150)
    status: BookStatus = "planned"
    rating: Optional[int] = Field(default=None, ge=1, le=5)
    notes: Optional[str] = None


class BookCreate(BookBase):
    pass


class BookUpdate(BookBase):
    pass


class BookOut(BookBase):
    id: int
    model_config = ConfigDict(from_attributes=True)
