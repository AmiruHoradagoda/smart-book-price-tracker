from pathlib import Path


BOOKS_FILE = Path(__file__).resolve().parent.parent / "db" / "books.json"


def get_all_books():
	with open(BOOKS_FILE, "r", encoding="utf-8") as books_file:
		print(f"Placeholder: get all books from {books_file.name}")


def add_book():
	with open(BOOKS_FILE, "r", encoding="utf-8") as books_file:
		print(f"Placeholder: add a book using {books_file.name}")


def search_books():
	with open(BOOKS_FILE, "r", encoding="utf-8") as books_file:
		print(f"Placeholder: search books in {books_file.name}")


def update_book():
	with open(BOOKS_FILE, "r", encoding="utf-8") as books_file:
		print(f"Placeholder: update a book in {books_file.name}")


def delete_book():
	with open(BOOKS_FILE, "r", encoding="utf-8") as books_file:
		print(f"Placeholder: delete a book from {books_file.name}")
