"""
LogEntry - the core data unit of SentryLog.

Demonstrates:
    - core data types (str, int, float, bool)
    - a tuple for the immutable (ip, port) connection pair
    - a classmethod factory (from_raw_string / from_csv_row)
    - a staticmethod helper (service lookup)
    - a property (computed severity)
    - dunder methods for printing, equality and sorting
"""

from __future__ import annotations

from .constants import PORT_SERVICES
from .enums_ import Severity
from .exceptions import InvalidLogFormatError


class LogEntry:
    def __init__(
        self,
        timestamp: str,
        ip: str,
        port: int,
        protocol: str,
        payload: str,
        failed_login: bool = False,
    ) -> None:
        self.timestamp: str = timestamp          # str
        self.ip: str = ip                        # str
        self.port: int = port                    # int
        self.protocol: str = protocol            # str
        self.payload: str = payload              # str
        self.failed_login: bool = failed_login    # bool
        self.risk_score: float = 0.0             # float, filled in later by detectors

    # --- tuple demonstration ---
    @property
    def connection(self) -> tuple[str, int]:
        """Returns the (ip, port) pair as an immutable tuple."""
        return (self.ip, self.port)

    # --- computed property based on risk_score ---
    @property
    def severity(self) -> Severity:
        if self.risk_score >= 9:
            return Severity.CRITICAL
        elif self.risk_score >= 6:
            return Severity.HIGH
        elif self.risk_score >= 3:
            return Severity.MEDIUM
        return Severity.LOW

    # --- staticmethod: doesn't need instance or class state ---
    @staticmethod
    def lookup_service(port: int) -> str:
        return PORT_SERVICES.get(port, "Unknown")

    # --- classmethod factories: alternative constructors ---
    @classmethod
    def from_raw_string(cls, raw_line: str) -> "LogEntry":
        """
        Parses a pipe-delimited TXT log line:
            "<timestamp>|<ip>|<port>|<protocol>|<payload>|<failed_login>"
        """
        try:
            parts = raw_line.strip().split("|")
            timestamp, ip, port_str, protocol, payload, failed_str = parts
            return cls(
                timestamp=timestamp,
                ip=ip,
                port=int(port_str),
                protocol=protocol,
                payload=payload,
                failed_login=(failed_str.strip().lower() == "true"),
            )
        except (ValueError, IndexError) as exc:
            raise InvalidLogFormatError(f"Could not parse TXT line: {raw_line!r}") from exc

    @classmethod
    def from_csv_row(cls, row: dict[str, str]) -> "LogEntry":
        """Parses a CSV DictReader row into a LogEntry."""
        try:
            return cls(
                timestamp=row["timestamp"],
                ip=row["ip"],
                port=int(row["port"]),
                protocol=row["protocol"],
                payload=row["payload"],
                failed_login=(row["failed_login"].strip().lower() == "true"),
            )
        except (KeyError, ValueError) as exc:
            raise InvalidLogFormatError(f"Could not parse CSV row: {row!r}") from exc

    def to_csv_row(self) -> dict[str, str]:
        """Serializes this entry back into a CSV-writable dict."""
        return {
            "timestamp": self.timestamp,
            "ip": self.ip,
            "port": str(self.port),
            "protocol": self.protocol,
            "payload": self.payload,
            "failed_login": str(self.failed_login),
        }

    # --- dunder methods ---
    def __repr__(self) -> str:
        return (
            f"LogEntry(ip={self.ip}, port={self.port}, "
            f"service={self.lookup_service(self.port)}, "
            f"severity={self.severity}, risk={self.risk_score:.1f})"
        )

    def __lt__(self, other: "LogEntry") -> bool:
        return self.risk_score < other.risk_score

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, LogEntry):
            return NotImplemented
        return self.connection == other.connection and self.timestamp == other.timestamp
