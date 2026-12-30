from configparser import Error
from decimal import Decimal

import requests

try:
    response = requests.get(
        "https://open.er-api.com/v6/latest/GBP",
        timeout=10,
    )
    response.raise_for_status()
    data = response.json()
except requests.RequestException as error:
    raise ValueError("Failed to fetch exchange rates.") from error

currency_types = data["rates"]


def convet_to_local(value, currency) -> Decimal:
    if currency not in currency_types:
        raise Error("Currency type not supported")

    return Decimal(value * Decimal(currency_types[currency])).quantize(Decimal("0.01"))
