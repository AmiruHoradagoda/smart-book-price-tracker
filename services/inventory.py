from models.book import Book
from storage import json_storage


def add_book(book: Book):
    book_record = book.to_dict()
    try:
        json_storage.add_book(book_record)
        print("Saved Book sucessfully...")
    except Exception as error:
        print(f"Something went wrong\nerror: {error}")


def view_all_books(page, page_size=10):
    books = [Book.from_dict(recode) for recode in json_storage.get_all_books()]
    total_books = len(books)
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


def search_books(title: str):
    filtered_brecodes = json_storage.search_books(title)
    return [Book.from_dict(brecode) for brecode in filtered_brecodes]


def update_book():
    json_storage.update_book()
    print("Update Book selected.")


def delete_book():
    json_storage.delete_book()
    print("Delete Book selected.")
