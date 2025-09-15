from typing import List, Optional
from sqlalchemy.orm import Session
from app.domain.book_entity import Book, BookORM
from app.infrastructure.book_repository import BookRepository

class BookService:
    def __init__(self, repository: BookRepository):
        self.repository = repository

    def create_book(self, db: Session, book_data: dict) -> BookORM:
        return self.repository.create(db, book_data)
    
    def get_books(self, db: Session) -> List[BookORM]:
        return self.repository.get_all(db)
    
    def get_book(self, db: Session, book_id: int) -> Optional[BookORM]:
        return self.repository.get_by_id(db, book_id)
    
    def update_book(self, db: Session, book_id: int, update_data: dict) -> Optional[BookORM]:
        existing_book = self.repository.get_by_id(db, book_id)
        if not existing_book:
            return None
        
        return self.repository.update(db, book_id, update_data)
    
    def delete_book(self, db: Session, book_id: int) -> bool:
        return self.repository.delete(db, book_id)