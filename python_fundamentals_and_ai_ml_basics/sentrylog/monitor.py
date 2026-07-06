"""
SecurityMonitor - the orchestrator.

Ties together LogEntry ingestion, the polymorphic detector list,
IP reputation tracking, and the firewall. Also owns the report-building
logic (list & dict comprehensions live here).
"""

from __future__ import annotations

from .detectors import DEFAULT_DETECTORS, ThreatDetector
from .exceptions import InvalidLogFormatError
from .models import LogEntry
from .tracking import Firewall, IPReputationTracker


class SecurityMonitor:
    RISK_PER_ALERT = 4.0

    def __init__(self, detectors: list[ThreatDetector] | None = None) -> None:
        self.logs: list[LogEntry] = []
        self.detectors: list[ThreatDetector] = detectors if detectors is not None else list(DEFAULT_DETECTORS)
        self.reputation = IPReputationTracker()
        self.firewall = Firewall()
        self.alerts: list[dict] = []

        # per-detector working state (used by stateful detectors)
        self.failed_login_counts: dict[str, int] = {}
        self.ip_ports_seen: dict[str, set[int]] = {}

    # ---------- ingestion ----------
    def ingest_entries(self, entries: list[LogEntry]) -> None:
        """Directly ingest already-parsed LogEntry objects (e.g. from file_io)."""
        self.logs.extend(entries)

    def ingest_raw_lines(self, raw_lines: list[str]) -> None:
        """Ingest raw pipe-delimited strings directly (e.g. generated in-memory)."""
        for line in raw_lines:
            try:
                self.logs.append(LogEntry.from_raw_string(line))
            except InvalidLogFormatError as exc:
                print(f"[!] Skipping malformed line: {exc}")

    # ---------- detection ----------
    def run_detection(self) -> None:
        """
        Polymorphism in action: every detector is called the same way
        (detector.detect(log, self)) regardless of its concrete subclass.
        """
        for log in self.logs:
            for detector in self.detectors:
                reason = detector.detect(log, self)
                if reason:
                    self._raise_alert(log, detector.name, reason)

    def _raise_alert(self, log: LogEntry, detector_name: str, reason: str) -> None:
        log.risk_score += self.RISK_PER_ALERT
        self.reputation.bump(log.ip, self.RISK_PER_ALERT)
        self.alerts.append(
            {
                "timestamp": log.timestamp,
                "ip": log.ip,
                "port": log.port,
                "detector": detector_name,
                "reason": reason,
                "severity": str(log.severity),
            }
        )
        if self.reputation.score_for(log.ip) >= self.firewall.AUTO_BLOCK_THRESHOLD:
            self.firewall.block(log.ip)

    # ---------- reporting (list & dict comprehensions live here) ----------
    def high_risk_logs(self, threshold: float = 6.0) -> list[LogEntry]:
        return [log for log in self.logs if log.risk_score >= threshold]

    def unique_ips(self) -> list[str]:
        return list({log.ip for log in self.logs})

    def alerts_by_severity(self) -> dict[str, int]:
        counts: dict[str, int] = {}
        for alert in self.alerts:
            sev = alert["severity"]
            counts[sev] = counts.get(sev, 0) + 1
        return counts

    def service_traffic_summary(self) -> dict[str, int]:
        services = [LogEntry.lookup_service(log.port) for log in self.logs]
        return {svc: services.count(svc) for svc in set(services)}

    def generate_report(self) -> str:
        from datetime import datetime

        lines: list[str] = []
        lines.append("=" * 60)
        lines.append("SENTRYLOG SECURITY REPORT")
        lines.append(f"Generated: {datetime.now().isoformat(timespec='seconds')}")
        lines.append("=" * 60)
        lines.append(f"Total log entries analyzed : {len(self.logs)}")
        lines.append(f"Unique source IPs           : {len(self.unique_ips())}")
        lines.append(f"Total alerts raised          : {len(self.alerts)}")
        lines.append(f"IPs auto-blocked             : {len(self.firewall.blocked_ips)}")
        lines.append("")

        lines.append("-- Top Offending IPs --")
        for ip, score in self.reputation.top_offenders():
            status = "BLOCKED" if self.firewall.is_blocked(ip) else "monitored"
            lines.append(f"   {ip:<15} risk={score:5.1f}   [{status}]")
        lines.append("")

        lines.append("-- Alerts by Severity --")
        for sev, count in self.alerts_by_severity().items():
            lines.append(f"   {sev:<10}: {count}")
        lines.append("")

        lines.append("-- Traffic by Service --")
        for svc, count in self.service_traffic_summary().items():
            lines.append(f"   {svc:<12}: {count}")
        lines.append("")

        lines.append("-- High Risk Log Entries (risk >= 6.0) --")
        for log in sorted(self.high_risk_logs(), reverse=True):
            lines.append(f"   {log!r}")

        lines.append("=" * 60)
        return "\n".join(lines)
