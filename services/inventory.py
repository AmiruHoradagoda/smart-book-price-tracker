from models.book import Book
from storage import json_storage


def add_book(book: Book):
    book_record = book.to_dict()
    json_storage.add_book(book_record)
    print("Add Book selected.")


def view_all_books():
    json_storage.get_all_books()
    print("View All Books selected.")


def search_books():
    json_storage.search_books()
    print("Search Books selected.")


def update_book():
    json_storage.update_book()
    print("Update Book selected.")


def delete_book():
    json_storage.delete_book()
    print("Delete Book selected.")
