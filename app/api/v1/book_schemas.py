from pydantic import BaseModel, Field
from typing import Optional

class BookCreateRequest(BaseModel):
    title: str = Field(..., min_length=1, example="The Pragmatic Programmer")
    author: str = Field(..., min_length=1, example="Andrew Hunt and David Thomas")
    description: Optional[str] = Field(default="", example="A book about software craftsmanship and best practices.")
    rating: int = Field(..., ge=1, le=5, example=5)
    stocked: bool = Field(..., example=True)

class BookUpdateRequest(BaseModel):
    title: Optional[str] = Field(None, min_length=1, example="Refactoring")
    author: Optional[str] = Field(None, min_length=1, example="Martin Fowler")
    description: Optional[str] = Field(None, example="Improving the design of existing code.")
    rating: Optional[int] = Field(None, ge=1, le=5, example=4)
    stocked: Optional[bool] = Field(None, example=False)

class BookResponse(BaseModel):
    id: int = Field(..., example=1)
    title: str = Field(..., example="The Pragmatic Programmer")
    author: str = Field(..., example="Andrew Hunt and David Thomas")
    description: str = Field(..., example="A book about software craftsmanship and best practices.")
    rating: int = Field(..., example=5)
    stocked: bool = Field(..., example=True)

class MessageResponse(BaseModel):
    message: str = Field(..., example="Book deleted successfully.")
