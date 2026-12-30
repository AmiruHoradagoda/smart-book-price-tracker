from decimal import Decimal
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
                Book(book_id=str(uuid4()), **book).to_dict() for book in scraped_books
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
                book_id = str(uuid4())
                title = input("Enter the book title: ")
                price = Decimal(input("Enter the book price: "))
                currency = "LKR"
                print("Enter 1 for InStock 0 for OutofStock")
                availability_index = input("Enter the books availability: ").strip()
                availability = (
                    "In stock" if availability_index == "1" else "Out of stock"
                )
                source_url = input("Enter the book source_url: ").strip()
                book = Book(
                    book_id=book_id,
                    title=title,
                    price=price,
                    currency=currency,
                    availability=availability,
                    source_url=source_url or None,
                )

                add_book(book)
            case "3":
                page = 1
                page_size = 10
                total_pages = view_all_books(page, page_size)
                while total_pages > 0:
                    choice = input("Enter your choise: ").strip().upper()
                    match choice:
                        case "N":
                            page += 1
                        case "P":
                            page -= 1
                        case "Q":
                            break
                        case _:
                            print("Invalid choise")
                    view_all_books(page, page_size)

            case "4":
                search_title = input("Search text : ")
                searched_books = search_books(search_title)
                if not searched_books:
                    print("No books found.")
                for book in searched_books:
                    print(book)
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
