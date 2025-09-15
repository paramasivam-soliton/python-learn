from pydantic import BaseModel, Field

class Book(BaseModel):
    id: int
    title: str = Field(..., min_length=3)
    author: str = Field(..., min_length=3)
    description: str = Field(default="")
    rating: int = Field(..., ge=1, le=5)
    stocked: bool = Field(default=True)
