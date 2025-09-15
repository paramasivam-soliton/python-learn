from fastapi import APIRouter, HTTPException, status
from typing import List
from app.domain.book_entity import Book
from app.application.book_service import BookService
from app.infrastructure.book_repository import BookRepository

from app.api.v1.book_schemas import (
    BookCreateRequest,
    BookUpdateRequest,
    BookResponse,
    MessageResponse
)

router = APIRouter()

# Dependency injection
repository = BookRepository()
service = BookService(repository)

@router.get(
    "/",
    response_model=List[BookResponse],
    status_code=status.HTTP_200_OK,
    summary="Get all books",
    response_description="List of all books"
)
def get_books():
    return service.get_books()