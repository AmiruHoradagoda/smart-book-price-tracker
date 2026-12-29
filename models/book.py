from decimal import Decimal
from uuid import uuid4


class Book:
    def __init__(
        self,
        title: str,
        price: Decimal,
        currency: str,
        availability: str,
        source_url: str | None = None,
    ):
        self.id = str(uuid4())
        self.title = title
        self.price = price
        self.currency = currency
        self.availability = availability
        self.source_url = source_url

    @property
    def price(self) -> Decimal:
        return self._price

    @price.setter
    def price(self, value: Decimal) -> None:
        if not value.is_finite() or value < 0:
            raise ValueError("Invalid book price")

        self._price = value
