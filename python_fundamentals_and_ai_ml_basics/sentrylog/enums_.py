"""Enumerations used across SentryLog."""

from enum import Enum


class Severity(Enum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3
    CRITICAL = 4

    def __str__(self) -> str:
        return self.name


class FileFormat(Enum):
    """Supported file formats for both reading logs and writing reports."""
    TXT = "txt"
    CSV = "csv"
    JSON = "json"

    @classmethod
    def from_path(cls, path: str) -> "FileFormat":
        """Infer a FileFormat from a file path's extension."""
        ext = path.rsplit(".", 1)[-1].lower() if "." in path else ""
        for fmt in cls:
            if fmt.value == ext:
                return fmt
        raise ValueError(f"Unrecognized file extension: '.{ext}'")
