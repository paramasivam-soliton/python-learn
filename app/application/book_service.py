from typing import List, Optional
from app.domain.book_entity import Book
from app.infrastructure.book_repository import BookRepository

class BookService:
    def __init__(self, repository: BookRepository):
        self.repository = repository
    
    def get_books(self) -> List[Book]:
        return self.repository.get_all()