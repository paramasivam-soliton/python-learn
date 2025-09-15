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
