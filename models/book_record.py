from typing import TypedDict


class BookRecord(TypedDict):
    """
    to manage json file recodes behavior
    """

    id: str
    title: str
    price: str
    currency: str
    availability: str
    source_url: str | None
