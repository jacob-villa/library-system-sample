import argparse

from library.database import Library, LibraryError


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Library management system")
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("add", help="add a book")
    add.add_argument("title")
    add.add_argument("author")
    commands.add_parser("list", help="list all books")
    borrow = commands.add_parser("borrow", help="borrow a book")
    borrow.add_argument("book_id", type=int)
    borrow.add_argument("name")
    give_back = commands.add_parser("return", help="return a book")
    give_back.add_argument("book_id", type=int)
    return parser


def main() -> None:
    args = build_parser().parse_args()
    library = Library()
    # Test for type check
    library.get_book("1")
    try:
        if args.command == "add":
            print(f"Added book {library.add_book(args.title, args.author)}")
        elif args.command == "list":
            for book in library.list_books():
                status = "available" if book.available else f"with {book.borrower}"
                print(f"{book.id}. {book.title} by {book.author} ({status})")
        elif args.command == "borrow":
            library.borrow_book(args.book_id, args.name)
            print("Book borrowed")
        else:
            library.return_book(args.book_id)
            print("Book returned")
    except LibraryError as error:
        raise SystemExit(f"Error: {error}") from error
    finally:
        library.close()


if __name__ == "__main__":
    main()
