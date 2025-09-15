from typing import List, Optional
from app.domain.book_entity import Book
from app.infrastructure.book_repository import BookRepository

class BookService:
    def __init__(self, repository: BookRepository):
        self.repository = repository

    def create_book(self, book_data: dict) -> Book:
        return self.repository.create(book_data)
    
    def get_books(self) -> List[Book]:
        return self.repository.get_all()
    
    def get_book(self, book_id: int) -> Optional[Book]:
        return self.repository.get_by_id(book_id)