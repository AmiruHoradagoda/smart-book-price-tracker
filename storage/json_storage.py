import json
from pathlib import Path
from typing import cast

from models.book_record import BookRecord

BOOKS_FILE = Path(__file__).resolve().parent.parent / "db" / "books.json"


def is_db_empty() -> bool:
    try:
        content = BOOKS_FILE.read_text(encoding="utf-8")
    except FileNotFoundError:
        return True

    if not content.strip():
        return True

    records = json.loads(content)
    if not isinstance(records, list):
        raise TypeError("The books database must contain a JSON list.")

    return not records


def initalize_db(book_records: list[BookRecord]) -> None:
    BOOKS_FILE.parent.mkdir(parents=True, exist_ok=True)
    with BOOKS_FILE.open("w", encoding="utf-8") as books_file:
        json.dump(book_records, books_file, indent=4, ensure_ascii=False)
        books_file.write("\n")


def add_book(book_recode: BookRecord):
    with open(BOOKS_FILE, "r", encoding="utf-8") as books_file:
        data = json.load(books_file)
        data.append(book_recode)
    with open(BOOKS_FILE, "w", encoding="utf-8") as books_file:
        json.dump(data, books_file, indent=4, ensure_ascii=False)


def get_all_books() -> list[BookRecord]:
    with open(BOOKS_FILE, "r", encoding="utf-8") as books_file:
        data = json.load(books_file)
    book_records = cast(list[BookRecord], data)

    return book_records


def get_book_byId(book_id: str) -> BookRecord | None:

    book_records = get_all_books()

    for brecord in book_records:
        if brecord["id"] == book_id:
            return brecord


def search_books(title: str) -> list[BookRecord]:
    book_records = get_all_books()
    resuts: list[BookRecord] = []
    for brecode in book_records:
        if title.lower() in brecode["title"].lower():
            resuts.append(brecode)
    return resuts


def update_book(book_id: str, update_book: BookRecord):
    book_records = get_all_books()
    for index, brecode in enumerate(book_records):
        if brecode["id"] == book_id:
            book_records[index] = update_book
    with open(BOOKS_FILE, "w", encoding="utf-8") as books_file:
        json.dump(book_records, books_file, indent=4, ensure_ascii=False)


def delete_book(book_id: str) -> BookRecord:
    book_records = get_all_books()
    for index, brecorde in enumerate(book_records):
        if brecorde["id"] == book_id:
            deleted_book = book_records.pop(index)
            with open(BOOKS_FILE, "w", encoding="utf-8") as books_file:
                json.dump(book_records, books_file, indent=4, ensure_ascii=False)
            return deleted_book
    raise ValueError(f"Book not found: {book_id}")
