from typing import List, Optional
from app.domain.book_entity import Book

class BookRepository:
    def __init__(self):
        self._books: List[Book] = []
        self._id_counter = 1
    
    def create(self, book_data: dict) -> Book:
        book = Book(id=self._id_counter, **book_data)
        self._id_counter += 1
        self._books.append(book)
        return book

    def get_all(self) -> List[Book]:
        return self._books
    
    def get_by_id(self, book_id: int) -> Optional[Book]:
        for book in self._books:
            if book.id == book_id:
                return book
        return None
    
    def update(self, book_id: int, update_data: dict) -> Optional[Book]:
        for idx, book in enumerate(self._books):
            if book.id == book_id:
                updated_book = book.model_copy(update=update_data, deep=True)
                self._books[idx] = updated_book
                return updated_book
        return None
    
    def delete(self, book_id: int) -> bool:
        for idx, book in enumerate(self._books):
            if book.id == book_id:
                del self._books[idx]
                return True
        return False
