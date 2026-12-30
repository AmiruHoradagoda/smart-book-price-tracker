from decimal import Decimal, InvalidOperation
from json import JSONDecodeError
from pathlib import Path
from uuid import uuid4

from exceptions.custom_exceptions import ScrapingError
from exporters.base_exporter import BaseExporter
from exporters.csv_exporter import CsvExporter
from exporters.text_exporter import TextExporter
from models.book import Book
from services.currency_converter import convet_to_local
from services.inventory import (
    add_book,
    delete_book,
    get_all_books,
    get_book_byId,
    search_books,
    update_book,
    view_all_books,
)
from services.report import generate_summary
from services.scraper import BookScraper
from storage import json_storage

LOCAL_CURENCY_TYPE = "LKR"


def export_report() -> None:

    print("\n===== EXPORT REPORT =====")
    print("1. CSV")
    print("2. TXT")

    choice = input("Select format: ").strip()

    exporter: BaseExporter

    match choice:
        case "1":
            exporter = CsvExporter()
            file_path = Path("reports/summary.csv")

        case "2":
            exporter = TextExporter()
            file_path = Path("reports/summary.txt")

        case _:
            print("Invalid choice.")
            return

    try:
        books = get_all_books()

        summary = generate_summary(books)

        exporter.export(summary, file_path)

        print(f"Report exported to: {file_path}")

    except (OSError, ValueError) as error:
        print(f"Export failed: {error}")


def main():
    try:
        if json_storage.is_db_empty():
            print("Initializing the database with books from 2 pages...")
            scraped_books = BookScraper().scrape(max_pages=2)
            records = []
            for scraped_book in scraped_books:
                if scraped_book["currency"] != LOCAL_CURENCY_TYPE:
                    scraped_book["price"] = convet_to_local(
                        scraped_book["price"], LOCAL_CURENCY_TYPE
                    )
                    scraped_book["currency"] = LOCAL_CURENCY_TYPE
                records.append(Book(book_id=str(uuid4()), **scraped_book).to_dict())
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
        print(" 7. generate report")
        print(" 0. Exit")
        print("\n" + "=" * 40)

        choice = input("Enter your choice: ").strip()

        match choice:
            case "1":
                print("Scrape Books selected.")
            case "2":
                try:
                    book_id = str(uuid4())
                    title = input("Enter the book title: ")
                    price = Decimal(input("Enter the book price: ").strip())
                    currency = "LKR"
                    availability_index = input(
                        "Availability (1 = In stock, 0 = Out of stock): "
                    ).strip()
                    if availability_index not in {"0", "1"}:
                        print("Availability must be 1 or 0.")
                        continue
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

                except InvalidOperation:
                    print("Invalid price. Enter a number such as 1250.50.")
                except JSONDecodeError:
                    print("The books database contains invalid JSON.")
                except ValueError as error:
                    print(f"Invalid book details: {error}")
                except OSError as error:
                    print(f"Failed to save the book: {error}")

            case "3":
                try:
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
                except JSONDecodeError:
                    print("The books database contains invalid JSON.")
                except InvalidOperation:
                    print("A stored book contains an invalid price.")
                except (ValueError, TypeError, KeyError) as error:
                    print(f"Invalid book data: {error}")
                except OSError as error:
                    print(f"Failed to read the books database: {error}")

            case "4":
                search_title = input("Search text: ").strip()
                if not search_title:
                    print("Enter a title to search.")
                    continue

                try:
                    searched_books = search_books(search_title)

                    if not searched_books:
                        print("No books found.")

                    for book in searched_books:
                        print(book)

                except JSONDecodeError:
                    print("The books database contains invalid JSON.")
                except InvalidOperation:
                    print("A matching book contains an invalid price.")
                except (ValueError, TypeError, KeyError) as error:
                    print(f"Invalid book data: {error}")
                except OSError as error:
                    print(f"Failed to search the books database: {error}")

            case "5":
                book_id = input("Enter the book id: ").strip()
                try:
                    book = get_book_byId(book_id)
                    if not book:
                        print("Can't find the book")
                        continue
                    print("Current book record:", book)
                    print(
                        "Leave blank to keep a value. Use 'null' to clear feilds(only soure url allowd to null)."
                    )
                    title = input("Enter the book title: ").strip() or book.title
                    price_text = input("Enter the book price: ").strip()
                    price = Decimal(price_text) if price_text else book.price
                    availability_index = input(
                        "Availability (1 = In stock, 0 = Out of stock): "
                    ).strip()

                    availability = book.availability
                    if availability_index == "1":
                        availability = "In stock"
                    elif availability_index == "0":
                        availability = "Out of stock"
                    elif availability_index:
                        print("Invalid availability.")
                        continue
                    source_url_text = input("Enter the book source URL: ").strip()
                    source_url = book.source_url
                    if source_url_text.lower() == "null":
                        source_url = None
                    elif source_url_text:
                        source_url = source_url_text
                    updated_book = Book(
                        book_id=book_id,
                        title=title,
                        price=price,
                        currency=book.currency,
                        availability=availability,
                        source_url=source_url,
                    )

                    update_book(book_id, updated_book)
                except JSONDecodeError:
                    print("The books database contains invalid JSON.")
                except InvalidOperation:
                    print("Invalid price in the input or stored book.")
                except (ValueError, TypeError, KeyError) as error:
                    print(f"Invalid book details: {error}")
                except OSError as error:
                    print(f"Failed to read or update the book: {error}")
            case "6":
                book_id = input("Enter the book id: ").strip()
                try:
                    book = delete_book(book_id)
                    print(f"{book} was deleted successfully.")
                except JSONDecodeError:
                    print("The books database contains invalid JSON.")
                except InvalidOperation:
                    print("The book record contains an invalid price.")
                except (TypeError, KeyError) as error:
                    print(f"Invalid book data: {error}")
                except ValueError as error:
                    print(error)
                except OSError as error:
                    print(f"Failed to delete book: {error}")
            case "7":
                export_report()
            case "0":
                print("Exiting...")
                break
            case _:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
