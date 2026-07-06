"""
File handling for SentryLog.

Two responsibilities live here:
    1. LogFileReader  -> reads raw log lines/rows from .txt or .csv files
    2. ReportExporter -> writes analysis reports out to .txt, .csv, or .json

Every disk operation is wrapped in explicit try/except blocks so that a
missing file, a bad extension, an empty file, or a permissions problem
surfaces as one of SentryLog's own exception types instead of a raw
traceback - this is the "file handling + exceptions" part of the app.
"""

from __future__ import annotations

import csv
import json
import os
from datetime import datetime

from .constants import ALERT_CSV_FIELDS, LOG_CSV_FIELDS
from .enums_ import FileFormat
from .exceptions import (
    EmptyLogFileError,
    InvalidLogFormatError,
    LogFileNotFoundError,
    ReportExportError,
    UnsupportedFileFormatError,
)
from .models import LogEntry


class LogFileReader:
    """Reads raw log entries from disk in either TXT or CSV format."""

    @staticmethod
    def read(path: str) -> list[LogEntry]:
        """
        Dispatches to the correct parser based on file extension.
        Raises:
            LogFileNotFoundError        - file doesn't exist
            UnsupportedFileFormatError  - extension isn't .txt or .csv
            EmptyLogFileError           - file has no usable rows
        """
        if not os.path.isfile(path):
            raise LogFileNotFoundError(f"Log file not found: '{path}'")

        try:
            fmt = FileFormat.from_path(path)
        except ValueError as exc:
            raise UnsupportedFileFormatError(str(exc)) from exc

        if fmt is FileFormat.TXT:
            entries = LogFileReader._read_txt(path)
        elif fmt is FileFormat.CSV:
            entries = LogFileReader._read_csv(path)
        else:
            raise UnsupportedFileFormatError(
                f"'{fmt.value}' is not a supported log input format (use .txt or .csv)"
            )

        if not entries:
            raise EmptyLogFileError(f"'{path}' contained no usable log entries")

        return entries

    @staticmethod
    def _read_txt(path: str) -> list[LogEntry]:
        entries: list[LogEntry] = []
        try:
            with open(path, "r", encoding="utf-8") as f:
                for line_number, raw_line in enumerate(f, start=1):
                    if not raw_line.strip():
                        continue  # skip blank lines
                    try:
                        entries.append(LogEntry.from_raw_string(raw_line))
                    except InvalidLogFormatError as exc:
                        print(f"[!] Line {line_number} in '{path}' skipped: {exc}")
        except PermissionError as exc:
            raise LogFileNotFoundError(f"Permission denied reading '{path}'") from exc
        except OSError as exc:
            raise LogFileNotFoundError(f"Could not read '{path}': {exc}") from exc
        return entries

    @staticmethod
    def _read_csv(path: str) -> list[LogEntry]:
        entries: list[LogEntry] = []
        try:
            with open(path, "r", encoding="utf-8", newline="") as f:
                reader = csv.DictReader(f)
                for row_number, row in enumerate(reader, start=2):  # header is row 1
                    try:
                        entries.append(LogEntry.from_csv_row(row))
                    except InvalidLogFormatError as exc:
                        print(f"[!] Row {row_number} in '{path}' skipped: {exc}")
        except PermissionError as exc:
            raise LogFileNotFoundError(f"Permission denied reading '{path}'") from exc
        except csv.Error as exc:
            raise InvalidLogFormatError(f"Malformed CSV file '{path}': {exc}") from exc
        except OSError as exc:
            raise LogFileNotFoundError(f"Could not read '{path}': {exc}") from exc
        return entries


class ReportExporter:
    """Writes SecurityMonitor results out to TXT, CSV, or JSON."""

    @staticmethod
    def export(monitor, path: str) -> None:
        """
        Dispatches to the correct writer based on file extension.
        Raises:
            UnsupportedFileFormatError - extension isn't .txt, .csv, or .json
            ReportExportError          - any failure while writing to disk
        """
        try:
            fmt = FileFormat.from_path(path)
        except ValueError as exc:
            raise UnsupportedFileFormatError(str(exc)) from exc

        try:
            if fmt is FileFormat.TXT:
                ReportExporter._export_txt(monitor, path)
            elif fmt is FileFormat.CSV:
                ReportExporter._export_csv(monitor, path)
            elif fmt is FileFormat.JSON:
                ReportExporter._export_json(monitor, path)
        except OSError as exc:
            raise ReportExportError(f"Failed writing report to '{path}': {exc}") from exc

    @staticmethod
    def _export_txt(monitor, path: str) -> None:
        with open(path, "w", encoding="utf-8") as f:
            f.write(monitor.generate_report())

    @staticmethod
    def _export_csv(monitor, path: str) -> None:
        """Writes the alert list out as CSV rows (one alert per row)."""
        with open(path, "w", encoding="utf-8", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=ALERT_CSV_FIELDS)
            writer.writeheader()
            for alert in monitor.alerts:
                writer.writerow({field: alert.get(field, "") for field in ALERT_CSV_FIELDS})

    @staticmethod
    def _export_json(monitor, path: str) -> None:
        payload = {
            "generated": datetime.now().isoformat(timespec="seconds"),
            "total_logs": len(monitor.logs),
            "alerts": monitor.alerts,
            "blocked_ips": monitor.firewall.blocked_ips,
            "top_offenders": monitor.reputation.top_offenders(),
        }
        with open(path, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2)


class SampleLogWriter:
    """Writes generated sample log lines out to TXT or CSV, for testing ingestion."""

    @staticmethod
    def write_txt(raw_lines: list[str], path: str) -> None:
        try:
            with open(path, "w", encoding="utf-8") as f:
                f.write("\n".join(raw_lines) + "\n")
        except OSError as exc:
            raise ReportExportError(f"Failed writing sample TXT log to '{path}': {exc}") from exc

    @staticmethod
    def write_csv(raw_lines: list[str], path: str) -> None:
        try:
            with open(path, "w", encoding="utf-8", newline="") as f:
                writer = csv.writer(f)
                writer.writerow(LOG_CSV_FIELDS)
                for line in raw_lines:
                    writer.writerow(line.split("|"))
        except OSError as exc:
            raise ReportExportError(f"Failed writing sample CSV log to '{path}': {exc}") from exc
