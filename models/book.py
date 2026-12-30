from decimal import Decimal

from models.book_record import BookRecord


class Book:
    """
    To manage progeamme book objects behavior
    """

    def __init__(
        self,
        book_id: str,
        title: str,
        price: Decimal,
        availability: str,
        currency: str = "GBP",
        source_url: str | None = None,
    ):
        self._id = book_id
        self._title = title
        self._price = price
        self._availability = availability
        self._currency = currency
        self._source_url = source_url

    def __str__(self) -> str:
        return f"{self.id}| {self.title} | {self.currency} {self.price} | {self.availability}"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Book):
            return NotImplemented

        return self.id == other.id

    def to_dict(self) -> BookRecord:

        return {
            "id": self.id,
            "title": self.title,
            "price": str(self.price),
            "currency": self.currency,
            "availability": self.availability,
            "source_url": self.source_url,
        }

    @classmethod
    def from_dict(cls, data: BookRecord) -> "Book":

        return cls(
            book_id=data["id"],
            title=data["title"],
            price=Decimal(data["price"]),
            currency=data["currency"],
            availability=data["availability"],
            source_url=data["source_url"],
        )

    # id
    @property
    def id(self) -> str:
        return self._id

    # title
    @property
    def title(self) -> str:
        return self._title

    @title.setter
    def title(self, value: str) -> None:
        if not value.strip():
            raise ValueError("Book title cannot be empty")

        self._title = value.strip()

    # price
    @property
    def price(self) -> Decimal:
        return self._price

    @price.setter
    def price(self, value: Decimal) -> None:
        if not value.is_finite() or value < 0:
            raise ValueError("Invalid book price")

        self._price = value

    # availability
    @property
    def availability(self) -> str:
        return self._availability

    @availability.setter
    def availability(self, value: str) -> None:

        valid_statuses = {"In stock", "Out of stock"}

        if value not in valid_statuses:
            raise ValueError("Invalid availability status")

        self._availability = value

    # currency
    @property
    def currency(self) -> str:
        return self._currency

    # source_url
    @property
    def source_url(self) -> str | None:
        return self._source_url
