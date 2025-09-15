from fastapi import APIRouter, HTTPException, status, Path, Depends
from sqlalchemy.orm import Session
from typing import List
from app.domain.book_entity import Book
from app.application.book_service import BookService
from app.infrastructure.book_repository import BookRepository
from app.infrastructure.database import get_db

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


@router.post(
    "/",
    response_model=BookResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a new book",
    response_description="The newly created book"
)
def create_book(book_request: BookCreateRequest, db: Session=Depends(get_db)):
    """
    Create a new book and return it.
    """
    return service.create_book(db, book_request.dict())


@router.get(
    "/",
    response_model=List[BookResponse],
    status_code=status.HTTP_200_OK,
    summary="Get all books",
    response_description="List of all books"
)
def get_books(db: Session=Depends(get_db)):
    """
    Retrieve all books.
    """
    return service.get_books(db)


@router.get(
    "/{book_id}",
    response_model=BookResponse,
    status_code=status.HTTP_200_OK,
    summary="Get a book by ID",
    response_description="The book with the specified ID"
)
def get_book(book_id: int = Path(gt=0), db: Session=Depends(get_db)):
    """
    Retrieve a book by its ID.
    """
    book = service.get_book(db, book_id)
    if not book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")
    return book

@router.put(
    "/{book_id}",
    response_model=MessageResponse,
    status_code=status.HTTP_200_OK,
    summary="Update a book by ID",
    response_description="The updated book"
)
def update_book(book_id: int, book_request: BookUpdateRequest, db: Session=Depends(get_db)):
    """
    Update a book by its ID.
    """
    updated_book = service.update_book(db, book_id, book_request.dict())
    if not updated_book:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")

    return {"message": "Book updated successfully"}

@router.delete(
    "/{book_id}",
    response_model=MessageResponse,
    status_code=status.HTTP_200_OK,
    summary="Delete a book by ID",
    response_description="A message confirming deletion"
)
def delete_book(book_id: int = Path(gt=0), db: Session=Depends(get_db)):
    """
    Delete a book by its ID.
    """
    if not service.delete_book(db, book_id):
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Book not found")

    return {"message": "Book deleted successfully"}