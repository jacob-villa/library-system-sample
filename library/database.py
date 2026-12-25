import sqlite3

from library.models import Book


class LibraryError(Exception):
    """Raised when a library rule is broken."""


class Library:
    def __init__(self, path: str = "library.db") -> None:
        self.connection = sqlite3.connect(path)
        with self.connection:
            self.connection.execute(
                "CREATE TABLE IF NOT EXISTS books ("
                "id INTEGER PRIMARY KEY, title TEXT NOT NULL, "
                "author TEXT NOT NULL, borrower TEXT)"
            )

    def close(self) -> None:
        self.connection.close()

    def add_book(self, title: str, author: str) -> int:
        title, author = title.strip(), author.strip()
        if not title or not author:
            raise LibraryError("Title and author are required")
        with self.connection:
            cursor = self.connection.execute(
                "INSERT INTO books (title, author) VALUES (?, ?)", (title, author)
            )
        if cursor.lastrowid is None:
            raise LibraryError("Book could not be saved")
        return cursor.lastrowid

    def get_book(self, book_id: int) -> Book:
        row = self.connection.execute(
            "SELECT id, title, author, borrower FROM books WHERE id = ?", (book_id,)
        ).fetchone()
        if row is None:
            raise LibraryError(f"No book with ID {book_id}")
        return Book(*row)

    def list_books(self) -> list[Book]:
        rows = self.connection.execute(
            "SELECT id, title, author, borrower FROM books ORDER BY id"
        )
        return [Book(*row) for row in rows]

    def borrow_book(self, book_id: int, borrower: str) -> None:
        if not borrower.strip():
            raise LibraryError("Borrower name is required")
        if not self.get_book(book_id).available:
            raise LibraryError("Book is already borrowed")
        self._set_borrower(book_id, borrower.strip())

    def return_book(self, book_id: int) -> None:
        if self.get_book(book_id).available:
            raise LibraryError("Book is not borrowed")
        self._set_borrower(book_id, None)

    def _set_borrower(self, book_id: int, borrower: str | None) -> None:
        with self.connection:
            self.connection.execute(
                "UPDATE books SET borrower = ? WHERE id = ?", (borrower, book_id)
            )
