"""Static lookup data shared across the SentryLog package."""

# Port -> service name
PORT_SERVICES: dict[int, str] = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    443: "HTTPS",
    3306: "MySQL",
    3389: "RDP",
    8080: "HTTP-Alt",
}

# Attack category -> list of substrings that indicate that attack type
THREAT_SIGNATURES: dict[str, list[str]] = {
    "SQLi": ["' OR '1'='1", "UNION SELECT", "DROP TABLE", "--", "xp_cmdshell"],
    "XSS": ["<script>", "onerror=", "javascript:"],
    "PathTraversal": ["../../", "..\\..\\", "/etc/passwd"],
}

# Column order used for CSV log files and CSV report exports
LOG_CSV_FIELDS: list[str] = [
    "timestamp", "ip", "port", "protocol", "payload", "failed_login",
]

ALERT_CSV_FIELDS: list[str] = [
    "timestamp", "ip", "port", "detector", "reason", "severity",
]
