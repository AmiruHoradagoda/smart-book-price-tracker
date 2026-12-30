from models.book import Book
from storage import json_storage


def add_book(book: Book):
    book_record = book.to_dict()
    json_storage.add_book(book_record)
    print("Saved Book sucessfully...")


def view_all_books(page, page_size=10) -> int:
    books = [Book.from_dict(recode) for recode in json_storage.get_all_books()]
    total_books = len(books)
    if total_books == 0:
        print("No books found.")
        return 0
    total_pages = (total_books + page_size - 1) // page_size

    start = (page - 1) * page_size
    end = start + page_size

    print("=" * 40, "BOOK INVENTORY", "=" * 40)
    print(f"page {page} of {total_pages} | Total books: {total_books}\n")
    for book in books[start:end]:
        print(book)
    print("\n")
    print("\n------------------------------------")
    if page < total_pages:
        print("[N] Next Page")
    if page > 1:
        print("[P] Previous Page")
    print("[Q] Back to Main Menu")
    return total_pages


def get_all_books() -> list[Book]:
    return [Book.from_dict(record) for record in json_storage.get_all_books()]


def get_book_byId(book_id: str) -> Book | None:
    brecord = json_storage.get_book_byId(book_id)
    if brecord is None:
        return None
    return Book.from_dict(brecord)


def search_books(title: str):
    filtered_brecodes = json_storage.search_books(title)
    return [Book.from_dict(brecode) for brecode in filtered_brecodes]


def update_book(book_id: str, update_book: Book):
    json_storage.update_book(book_id, update_book.to_dict())
    print("Book updated successfully.")


def delete_book(book_id: str) -> Book:
    book = get_book_byId(book_id)
    if book is None:
        raise ValueError(f"Book not found: {book_id}")

    json_storage.delete_book(book_id)
    return book
