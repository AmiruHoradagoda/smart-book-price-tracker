from abc import ABC, abstractmethod
from pathlib import Path

from services.report import ReportSummary


class BaseExporter(ABC):
    @abstractmethod
    def export(self, summary: ReportSummary, file_path: Path) -> None:
        pass
