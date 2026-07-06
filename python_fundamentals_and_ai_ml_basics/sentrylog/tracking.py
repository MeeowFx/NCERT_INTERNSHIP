"""
IPReputationTracker and Firewall - encapsulated state trackers.

Demonstrates encapsulation: internal dict/list state is private (prefixed
with an underscore) and only touched through methods, not directly.
"""

from __future__ import annotations


class IPReputationTracker:
    """Encapsulates a {ip: risk_score} dictionary with controlled access."""

    def __init__(self) -> None:
        self._scores: dict[str, float] = {}

    def bump(self, ip: str, amount: float) -> None:
        self._scores[ip] = self._scores.get(ip, 0.0) + amount

    def score_for(self, ip: str) -> float:
        return self._scores.get(ip, 0.0)

    def top_offenders(self, n: int = 5) -> list[tuple[str, float]]:
        return sorted(self._scores.items(), key=lambda pair: pair[1], reverse=True)[:n]

    def as_dict(self) -> dict[str, float]:
        return dict(self._scores)  # shallow copy protects internal state

    def __len__(self) -> int:
        return len(self._scores)


class Firewall:
    """Tracks blocked IPs. Backed by a list; demonstrates list operations."""

    AUTO_BLOCK_THRESHOLD = 8.0

    def __init__(self) -> None:
        self.blocked_ips: list[str] = []

    def block(self, ip: str) -> bool:
        if ip not in self.blocked_ips:
            self.blocked_ips.append(ip)
            return True
        return False

    def unblock(self, ip: str) -> bool:
        if ip in self.blocked_ips:
            self.blocked_ips.remove(ip)
            return True
        return False

    def is_blocked(self, ip: str) -> bool:
        return ip in self.blocked_ips
