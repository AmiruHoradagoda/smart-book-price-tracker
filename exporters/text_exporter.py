from pathlib import Path

from exporters.base_exporter import BaseExporter
from services.report import ReportSummary


class TextExporter(BaseExporter):
    def export(self, summary: ReportSummary, file_path: Path) -> None:

        cheapest = summary.cheapest_book
        expensive = summary.most_expensive_book

        file_path.parent.mkdir(parents=True, exist_ok=True)

        with file_path.open("w", encoding="utf-8") as file:
            file.write("BOOK INVENTORY REPORT\n")
            file.write("=" * 40 + "\n")

            file.write(f"Total Books: {summary.total_books}\n")

            file.write(f"Cheapest Book: {cheapest or 'N/A'}\n")

            file.write(f"Most Expensive Book: {expensive or 'N/A'}\n")

            average = (
                f"{summary.currency} {summary.average_price}"
                if summary.average_price is not None
                else "N/A"
            )

            file.write(f"Average Price: {average}\n")
