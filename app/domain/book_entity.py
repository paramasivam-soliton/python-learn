from pydantic import BaseModel, Field
from sqlalchemy import Column, Integer, String, Boolean, Text
from app.infrastructure.database import Base

class Book(BaseModel):
    id: int
    title: str = Field(..., min_length=3)
    author: str = Field(..., min_length=3)
    description: str = Field(default="")
    rating: int = Field(..., ge=1, le=5)
    stocked: bool = Field(default=True)

class BookORM(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    author = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    rating = Column(Integer, nullable=False)
    stocked = Column(Boolean, nullable=False)
