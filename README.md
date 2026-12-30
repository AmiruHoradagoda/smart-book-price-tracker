# Smart Book Price Tracker

A menu-driven Python application developed . It collects book details from [Books to Scrape](https://books.toscrape.com/), converts prices from GBP to LKR using a live exchange rate API, and manages a local book inventory.

## Features

*   Scrape book titles, prices, availability and source URLs from the first two catalogue pages when the local database is missing or empty.
*   Convert scraped prices from GBP to LKR using the ExchangeRate-API open endpoint.
*   Add, view, search, update and delete book records through the CLI.
*   View books with simple pagination.
*   Store and retrieve records using a local JSON file.
*   Generate inventory summary reports in CSV and TXT formats, including the total number of books, cheapest book, most expensive book and average price.

## Technologies

*   Python 3.10+
*   Requests
*   Beautiful Soup 4
*   JSON and CSV (Python standard library)

The application demonstrates object-oriented programming, encapsulation, inheritance, polymorphism, magic methods, exception handling, web scraping and API integration.

## Setup and Run

Clone the repository:

```
git clone https://github.com/AmiruHoradagoda/smart-book-price-tracker.git
cd smart-book-price-tracker
```

Create a virtual environment (optional):

```
python -m venv .venv
```

Activate it on Windows PowerShell:

```
.\.venv\Scripts\Activate.ps1
```

Install the dependencies and run the application:

```
python -m pip install -r requirements.txt
python main.py
```

An internet connection is required at startup to fetch exchange rates. Book data is stored in `db/books.json`, and generated reports are saved in the `reports/` directory.

## Project Structure

```
smart-book-price-tracker/
├── main.py                    # CLI and application initialization
├── models/                    # Book entity and data structures
├── services/                  # Scraping, inventory, currency and reports
├── storage/                   # JSON persistence
├── exporters/                 # CSV and TXT exporters
├── exceptions/                # Custom exceptions
├── db/                        # Generated local book data
├── reports/                    # Generated summary reports
└── requirements.txt
```
