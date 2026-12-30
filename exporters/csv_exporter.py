import csv
from pathlib import Path

from exporters.base_exporter import BaseExporter
from services.report import ReportSummary


class CsvExporter(BaseExporter):
    def export(self, summary: ReportSummary, file_path: Path) -> None:

        cheapest = summary.cheapest_book
        expensive = summary.most_expensive_book

        file_path.parent.mkdir(parents=True, exist_ok=True)

        with file_path.open("w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            writer.writerow(["Metric", "Value"])

            writer.writerows(
                [
                    ["Total Books", summary.total_books],
                    ["Cheapest Book", cheapest.title if cheapest else "N/A"],
                    ["Cheapest Price", cheapest.price if cheapest else "N/A"],
                    ["Most Expensive Book", expensive.title if expensive else "N/A"],
                    ["Most Expensive Price", expensive.price if expensive else "N/A"],
                    [
                        "Average Price",
                        summary.average_price
                        if summary.average_price is not None
                        else "N/A",
                    ],
                    ["Currency", summary.currency],
                ]
            )
