from typing import List, Optional
from app.domain.book_entity import Book

class BookRepository:
    def __init__(self):
        self._books: List[Book] = []
        self._id_counter = 1

    def get_all(self) -> List[Book]:
        return self._books
