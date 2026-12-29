from decimal import Decimal
from typing import TypedDict


class ScrapedBook(TypedDict):
    """
    To manage the Scrapped Books details
    """

    title: str
    price: Decimal
    currency: str
    availability: str
    source_url: str
