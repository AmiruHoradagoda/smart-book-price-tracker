from uuid import uuid4

from exceptions.custom_exceptions import ScrapingError
from models.book import Book
from services.inventory import (
    add_book,
    delete_book,
    search_books,
    update_book,
    view_all_books,
)
from services.scraper import BookScraper
from storage import json_storage


def main():
    try:
        if json_storage.is_db_empty():
            print("Initializing the database with books from 2 pages...")
            scraped_books = BookScraper().scrape(max_pages=2)
            records = [
                Book(book_id=str(uuid4()), **book).to_dict()
                for book in scraped_books
            ]
            json_storage.initalize_db(records)
            print(f"Saved {len(records)} books to the database.")
    except (ScrapingError, OSError, ValueError, TypeError) as error:
        print(f"Failed to initialize the database: {error}")
        return

    while True:
        print("=" * 40)
        print("       SMART BOOK PRICE TRACKER")
        print("=" * 40)
        print("\n 1. Scrape Books")
        print(" 2. Add Book")
        print(" 3. View All Books")
        print(" 4. Search Books")
        print(" 5. Update Book")
        print(" 6. Delete Book")
        print(" 0. Exit")
        print("\n" + "=" * 40)

        choice = input("Enter your choice: ").strip()

        match choice:
            case "1":
                print("Scrape Books selected.")
            case "2":
                add_book()
            case "3":
                view_all_books()
            case "4":
                search_books()
            case "5":
                update_book()
            case "6":
                delete_book()
            case "0":
                print("Exiting...")
                break
            case _:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
