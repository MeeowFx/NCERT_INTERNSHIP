"""Synthetic log generator, used to demo the app without real network captures."""

from __future__ import annotations

import random
from datetime import datetime, timedelta

from .constants import PORT_SERVICES


def generate_sample_logs(n: int = 40, seed: int | None = None) -> list[str]:
    """
    Produces n raw log lines in pipe-delimited format:
        "<timestamp>|<ip>|<port>|<protocol>|<payload>|<failed_login>"

    Mixes normal traffic with deliberately malicious entries so the
    detectors in detectors.py have something to catch.
    """
    if seed is not None:
        random.seed(seed)

    normal_ips = [f"192.168.1.{i}" for i in range(2, 20)]
    attacker_ips = ["203.0.113.7", "198.51.100.23", "45.33.32.156"]
    ports = list(PORT_SERVICES.keys())

    malicious_payloads = (
        ["' OR '1'='1' -- login" for _ in range(3)]
        + [f"<script>alert('{i}')</script>" for i in range(2)]
        + ["GET /../../etc/passwd" for _ in range(2)]
    )

    base_time = datetime(2026, 7, 6, 9, 0, 0)
    lines: list[str] = []

    for i in range(n):
        timestamp = (base_time + timedelta(seconds=i * 7)).isoformat()
        is_attack_turn = random.random() < 0.35

        if is_attack_turn:
            ip = random.choice(attacker_ips)
            port = random.choice(ports)
            payload = random.choice(malicious_payloads)
            failed_login = random.random() < 0.5
        else:
            ip = random.choice(normal_ips)
            port = random.choice(ports)
            payload = "normal request"
            failed_login = False

        protocol = "TCP" if port != 53 else "UDP"
        lines.append(f"{timestamp}|{ip}|{port}|{protocol}|{payload}|{failed_login}")

    return lines
