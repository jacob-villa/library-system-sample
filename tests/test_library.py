from collections.abc import Iterator
from pathlib import Path

import pytest

from library.database import Library, LibraryError


@pytest.fixture
def library(tmp_path: Path) -> Iterator[Library]:
    lib = Library(str(tmp_path / "test.db"))
    yield lib
    lib.close()


def test_add_book(library: Library) -> None:
    book_id = library.add_book("Dune", "Frank Herbert")
    assert library.get_book(book_id).title == "Dune"
    assert library.get_book(book_id).available


def test_borrow_and_return(library: Library) -> None:
    book_id = library.add_book("Dune", "Frank Herbert")
    library.borrow_book(book_id, "Aki")
    assert library.get_book(book_id).borrower == "Aki"
    library.return_book(book_id)
    assert library.get_book(book_id).available


def test_cannot_borrow_twice(library: Library) -> None:
    book_id = library.add_book("Dune", "Frank Herbert")
    library.borrow_book(book_id, "Aki")
    with pytest.raises(LibraryError):
        library.borrow_book(book_id, "Ben")


def test_missing_book(library: Library) -> None:
    with pytest.raises(LibraryError):
        library.get_book(99)


def test_blank_title(library: Library) -> None:
    with pytest.raises(LibraryError):
        library.add_book("  ", "Someone")
