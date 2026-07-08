"""
analytics.py - NumPy/Pandas powered analysis

Everything in monitor.py's original reporting methods (high_risk_logs,
unique_ips, alerts_by_severity, service_traffic_summary) was hand-rolled
with list/dict comprehensions - that's genuine, correct Python, but it's
also exactly the kind of "group values and summarize" work Pandas exists
for. This module re-expresses those same questions using a DataFrame, and
adds a few statistics (mean/median/percentiles/correlation) that would be
noticeably more tedious to hand-roll with plain Python.

Nothing here replaces the original comprehension-based methods - they're
still used for the live console dashboard/report, since they're fine for
that. This module is the "what would this look like with today's tools"
companion, wired in as CLI option 9.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from .models import LogEntry


def logs_to_dataframe(logs: list[LogEntry]) -> pd.DataFrame:
    """
    Converts the in-memory list[LogEntry] into a DataFrame - one row per
    log, one column per LogEntry attribute (plus two computed columns:
    service name and severity), so it can be sliced/grouped/aggregated
    the Pandas way instead of with manual loops.
    """
    rows = [
        {
            "timestamp": log.timestamp,
            "ip": log.ip,
            "port": log.port,
            "service": LogEntry.lookup_service(log.port),
            "protocol": log.protocol,
            "failed_login": log.failed_login,
            "risk_score": log.risk_score,
            "severity": str(log.severity),
        }
        for log in logs
    ]
    return pd.DataFrame(rows)


def alerts_to_dataframe(alerts: list[dict]) -> pd.DataFrame:
    """The monitor already stores alerts as list[dict] - a DataFrame is a
    one-line wrap away."""
    return pd.DataFrame(alerts)


class LogAnalytics:
    """Pandas/NumPy-based analysis over a SecurityMonitor's ingested logs."""

    def __init__(self, monitor) -> None:  # monitor: SecurityMonitor
        self.monitor = monitor
        self.df: pd.DataFrame = logs_to_dataframe(monitor.logs)

    def is_empty(self) -> bool:
        return self.df.empty

    # --- risk score statistics (NumPy under the hood via pandas) --------
    def risk_score_stats(self) -> dict:
        """
        Beginner-to-advanced note: df["risk_score"].mean()/.std() etc. are
        NumPy operations - a pandas Series wraps a NumPy array, so calling
        .mean() ultimately runs the same vectorized C code from Part A,
        just through a DataFrame-friendly interface.
        """
        scores = self.df["risk_score"]
        return {
            "count": int(scores.count()),
            "mean": round(float(scores.mean()), 2),
            "median": round(float(scores.median()), 2),
            "std_dev": round(float(scores.std(ddof=0)), 2),
            "min": round(float(scores.min()), 2),
            "max": round(float(scores.max()), 2),
            "p90": round(float(np.percentile(scores, 90)), 2),
        }

    # --- groupby summaries (Part B, §3) ----------------------------------
    def traffic_by_service(self) -> pd.Series:
        """Same question as monitor.service_traffic_summary(), answered
        with .value_counts() instead of a dict comprehension."""
        return self.df["service"].value_counts()

    def avg_risk_by_ip(self, top_n: int = 5) -> pd.Series:
        """Mean risk score per source IP, highest first - a groupby +
        aggregate + sort in a single chained expression."""
        return (
            self.df.groupby("ip")["risk_score"]
            .mean()
            .sort_values(ascending=False)
            .head(top_n)
            .round(2)
        )

    def severity_breakdown(self) -> pd.Series:
        """Same question as monitor.alerts_by_severity(), answered with
        .value_counts()."""
        return self.df["severity"].value_counts()

    # --- a correlation NumPy makes trivial --------------------------------
    def failed_login_risk_correlation(self) -> float | None:
        """
        Does a failed login attempt tend to coincide with a higher risk
        score for that same log line? Encode the boolean as 0/1 and let
        NumPy compute the Pearson correlation coefficient.
        """
        if self.df["failed_login"].nunique() < 2:
            return None  # np.corrcoef is undefined if one column has no variance
        failed_as_int = self.df["failed_login"].astype(int)
        corr_matrix = np.corrcoef(failed_as_int, self.df["risk_score"])
        return round(float(corr_matrix[0, 1]), 3)

    def summary_report(self) -> str:
        """Human-readable block combining all of the above - what CLI
        option 9 prints."""
        if self.is_empty():
            return "No logs ingested yet - nothing to analyze."

        lines: list[str] = []
        lines.append("=" * 60)
        lines.append("PANDAS / NUMPY DATA ANALYSIS  (Task 04 addition)")
        lines.append("=" * 60)

        stats = self.risk_score_stats()
        lines.append("\n-- Risk Score Statistics --")
        for key, value in stats.items():
            lines.append(f"   {key:<10}: {value}")

        lines.append("\n-- Traffic by Service (value_counts) --")
        for service, count in self.traffic_by_service().items():
            lines.append(f"   {service:<12}: {count}")

        lines.append(f"\n-- Top {min(5, self.df['ip'].nunique())} IPs by Average Risk (groupby) --")
        for ip, avg_risk in self.avg_risk_by_ip().items():
            lines.append(f"   {ip:<16}: {avg_risk}")

        if self.monitor.alerts:
            alerts_df = alerts_to_dataframe(self.monitor.alerts)
            lines.append("\n-- Alert Severity Breakdown (value_counts) --")
            for sev, count in alerts_df["severity"].value_counts().items():
                lines.append(f"   {sev:<10}: {count}")

        corr = self.failed_login_risk_correlation()
        lines.append("\n-- Failed-Login vs. Risk-Score Correlation (NumPy) --")
        if corr is None:
            lines.append("   Not enough variation in failed_login to compute a correlation.")
        else:
            lines.append(f"   Pearson r = {corr}  "
                          f"({'positive' if corr > 0 else 'negative' if corr < 0 else 'no'} relationship)")

        lines.append("=" * 60)
        return "\n".join(lines)
