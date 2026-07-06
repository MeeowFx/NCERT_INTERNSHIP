"""
Threat detectors - demonstrates inheritance and polymorphism.

Every detector shares the same interface (`detect(log, context)`), so
SecurityMonitor can loop over a list of mixed detector subclasses and call
`.detect()` uniformly without caring which concrete class it is.
"""

from __future__ import annotations

from typing import Optional, TYPE_CHECKING

from .constants import THREAT_SIGNATURES
from .models import LogEntry

if TYPE_CHECKING:
    from .monitor import SecurityMonitor


class ThreatDetector:
    """Base class. Subclasses MUST override detect()."""

    name: str = "BaseDetector"

    def detect(self, log: LogEntry, context: "SecurityMonitor") -> Optional[str]:
        raise NotImplementedError


class SQLInjectionDetector(ThreatDetector):
    name = "SQL Injection Detector"

    def detect(self, log: LogEntry, context: "SecurityMonitor") -> Optional[str]:
        for signature in THREAT_SIGNATURES["SQLi"]:
            if signature.lower() in log.payload.lower():
                return f"SQL Injection signature matched: '{signature}'"
        return None


class XSSDetector(ThreatDetector):
    name = "XSS Detector"

    def detect(self, log: LogEntry, context: "SecurityMonitor") -> Optional[str]:
        for signature in THREAT_SIGNATURES["XSS"]:
            if signature.lower() in log.payload.lower():
                return f"XSS signature matched: '{signature}'"
        return None


class PathTraversalDetector(ThreatDetector):
    name = "Path Traversal Detector"

    def detect(self, log: LogEntry, context: "SecurityMonitor") -> Optional[str]:
        for signature in THREAT_SIGNATURES["PathTraversal"]:
            if signature in log.payload:
                return f"Path traversal pattern matched: '{signature}'"
        return None


class BruteForceDetector(ThreatDetector):
    """Flags an IP once it accumulates too many failed logins."""

    name = "Brute Force Detector"
    FAILED_LOGIN_THRESHOLD = 3

    def detect(self, log: LogEntry, context: "SecurityMonitor") -> Optional[str]:
        if not log.failed_login:
            return None
        count = context.failed_login_counts.get(log.ip, 0) + 1
        context.failed_login_counts[log.ip] = count
        if count >= self.FAILED_LOGIN_THRESHOLD:
            return f"Brute force suspected: {count} failed logins from {log.ip}"
        return None


class PortScanDetector(ThreatDetector):
    """Flags an IP that touches too many distinct ports."""

    name = "Port Scan Detector"
    DISTINCT_PORT_THRESHOLD = 4

    def detect(self, log: LogEntry, context: "SecurityMonitor") -> Optional[str]:
        ports_touched = context.ip_ports_seen.setdefault(log.ip, set())
        ports_touched.add(log.port)
        if len(ports_touched) >= self.DISTINCT_PORT_THRESHOLD:
            return f"Port scan suspected: {log.ip} touched {len(ports_touched)} distinct ports"
        return None


# Convenience: the default set of detectors a fresh SecurityMonitor uses
DEFAULT_DETECTORS: list[ThreatDetector] = [
    SQLInjectionDetector(),
    XSSDetector(),
    PathTraversalDetector(),
    BruteForceDetector(),
    PortScanDetector(),
]
