from decimal import Decimal, InvalidOperation
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

from exceptions.custom_exceptions import ScrapingError
from models.scraped_book import ScrapedBook

URL = "https://books.toscrape.com/"
TIMEOUT = 10


class BookScraper:
    def __init__(self):
        self.url = URL
        self.timeout = TIMEOUT

    def fetch_page(self, url):
        try:
            response = requests.get(url, timeout=self.timeout)
            response.raise_for_status()
            return BeautifulSoup(response.content, "html.parser")
        except requests.RequestException as e:
            raise ScrapingError(f"Failed to fetch page: {url}") from e

    def parse_books(self, soup: BeautifulSoup, page_url: str) -> list[ScrapedBook]:

        results: list[ScrapedBook] = []

        books = soup.select("article.product_pod")

        for book in books:
            title_element = book.select_one("h3 a")
            price_element = book.select_one(".price_color")
            availability_element = book.select_one(".availability")

            if (
                title_element is None
                or price_element is None
                or availability_element is None
            ):
                continue

            title = title_element.get("title")
            href = title_element.get("href")

            if not isinstance(title, str) or not isinstance(href, str):
                continue

            try:
                price = Decimal(price_element.get_text(strip=True).replace("£", ""))

            except InvalidOperation:
                continue

            if not price.is_finite() or price < 0:
                continue

            if not title.strip():
                continue

            availability = availability_element.get_text(strip=True)

            result: ScrapedBook = {
                "title": title,
                "price": price,
                "currency": "GBP",
                "availability": availability,
                "source_url": urljoin(page_url, href),
            }

            results.append(result)

        return results

    def get_next_page(self, soup: BeautifulSoup, page_url: str) -> str | None:

        next_element = soup.select_one("li.next a")

        if next_element is None:
            return None

        href = next_element.get("href")

        if not isinstance(href, str) or not href.strip():
            return None

        return urljoin(page_url, href)

    def scrape(self, max_pages: int = 2) -> list[ScrapedBook]:

        if max_pages < 1:
            raise ValueError("max_pages must be at least 1")

        results: list[ScrapedBook] = []

        current_url: str | None = self.url

        for _ in range(max_pages):
            if current_url is None:
                break

            soup = self.fetch_page(current_url)

            page_books = self.parse_books(soup, current_url)

            if not page_books:
                raise ScrapingError(f"No valid books found: {current_url}")

            results.extend(page_books)

            current_url = self.get_next_page(soup, current_url)

        return results
