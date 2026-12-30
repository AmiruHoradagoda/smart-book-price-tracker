from dataclasses import dataclass
from decimal import Decimal

from models.book import Book


@dataclass
class ReportSummary:
    total_books: int
    cheapest_book: Book | None
    most_expensive_book: Book | None
    average_price: Decimal | None
    currency: str


def generate_summary(books: list[Book]) -> ReportSummary:

    if not books:
        return ReportSummary(
            total_books=0,
            cheapest_book=None,
            most_expensive_book=None,
            average_price=None,
            currency="GBP",
        )

    currencies = {book.currency for book in books}

    if len(currencies) > 1:
        raise ValueError("Cannot compare different currencies")

    cheapest_book = min(books, key=lambda book: book.price)

    most_expensive_book = max(books, key=lambda book: book.price)

    total_price = sum((book.price for book in books), Decimal(0))

    average_price = (total_price / len(books)).quantize(Decimal("0.01"))

    return ReportSummary(
        total_books=len(books),
        cheapest_book=cheapest_book,
        most_expensive_book=most_expensive_book,
        average_price=average_price,
        currency=books[0].currency,
    )
