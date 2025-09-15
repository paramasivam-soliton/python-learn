from sqlalchemy.orm import Session
from typing import List, Optional
from app.domain.book_entity import Book, BookORM

class BookRepository:
    def __init__(self):
        self._books: List[Book] = []
        self._id_counter = 1
    
    def create(self, db: Session, book_data: dict) -> BookORM:
        book = BookORM(**book_data)
        db.add(book)
        db.commit()
        db.refresh(book)
        return book

    def get_all(self, db: Session) -> List[BookORM]:
        return db.query(BookORM).all()
    
    def get_by_id(self, db: Session, book_id: int) -> Optional[BookORM]:
        return db.query(BookORM).filter(BookORM.id == book_id).first()
    
    def update(self, db: Session, book_id: int, update_data: dict) -> Optional[BookORM]:
        book = db.query(BookORM).filter(BookORM.id == book_id).first()
        if not book:
            return None
        for key, value in update_data.items():
            setattr(book, key, value)
        db.commit()
        db.refresh(book)
        return book
    
    def delete(self, db, book_id: int) -> bool:
        book = db.query(BookORM).filter(BookORM.id == book_id).first()
        if not book:
            return False
        db.delete(book)
        db.commit()
        return True
