"""Menu-driven command line front end for SentryLog."""

from __future__ import annotations

import os

from .exceptions import SentryLogError
from .file_io import LogFileReader, ReportExporter, SampleLogWriter
from .monitor import SecurityMonitor
from .sample_data import generate_sample_logs
from .analytics import LogAnalytics

SAMPLE_DIR = "sample_data"
REPORT_DIR = "reports"


def print_menu() -> None:
    print("\n" + "=" * 44)
    print("   SentryLog v2 — Mini SOC Simulator")
    print("=" * 44)
    print(" 1. Generate sample logs (in-memory)")
    print(" 2. Generate sample log FILES (.txt + .csv)")
    print(" 3. Load logs from a TXT or CSV file")
    print(" 4. Run threat detection")
    print(" 5. Show dashboard summary")
    print(" 6. Show full report (console)")
    print(" 7. Export report (.txt / .csv / .json)")
    print(" 8. List blocked IPs")
    print(" 9. Data analysis (NumPy / Pandas)")
    print(" 0. Exit")


def print_dashboard(monitor: SecurityMonitor) -> None:
    print("\n--- Dashboard ---")
    print(f"Logs ingested   : {len(monitor.logs)}")
    print(f"Unique IPs      : {len(monitor.unique_ips())}")
    print(f"Alerts raised   : {len(monitor.alerts)}")
    print(f"IPs blocked     : {len(monitor.firewall.blocked_ips)}")
    print("\nTop 5 riskiest IPs:")
    for ip, score in monitor.reputation.top_offenders():
        flag = "[BLOCKED]" if monitor.firewall.is_blocked(ip) else "[watch]  "
        print(f"  {flag} {ip:<16} risk={score:.1f}")


def handle_generate_files(monitor: SecurityMonitor) -> bool:
    """
    Writes sample log files to disk, then offers to load one of them
    immediately so the user isn't stuck with files on disk but nothing
    loaded into the monitor.

    Returns True if logs ended up loaded into the monitor, else False.
    """
    os.makedirs(SAMPLE_DIR, exist_ok=True)
    raw_lines = generate_sample_logs(40, seed=None)
    txt_path = os.path.join(SAMPLE_DIR, "sample_logs.txt")
    csv_path = os.path.join(SAMPLE_DIR, "sample_logs.csv")
    try:
        SampleLogWriter.write_txt(raw_lines, txt_path)
        SampleLogWriter.write_csv(raw_lines, csv_path)
        print(f"[+] Wrote {len(raw_lines)} lines to:")
        print(f"      {txt_path}")
        print(f"      {csv_path}")
    except SentryLogError as exc:
        print(f"[!] Failed to write sample files: {exc}")
        return False

    choice = input("Load one of these into SentryLog now? (txt/csv/n): ").strip().lower()
    path = {"txt": txt_path, "csv": csv_path}.get(choice)
    if path is None:
        print("[i] Skipped loading. Use option 3 later to load a file manually.")
        return False

    try:
        entries = LogFileReader.read(path)
    except SentryLogError as exc:
        print(f"[!] Could not load logs: {exc}")
        return False

    monitor.ingest_entries(entries)
    print(f"[+] Loaded {len(entries)} entries from '{path}'.")
    return True


def handle_load_from_file(monitor: SecurityMonitor) -> bool:
    path = input("Enter path to a .txt or .csv log file: ").strip()
    try:
        entries = LogFileReader.read(path)
    except SentryLogError as exc:
        # Catches LogFileNotFoundError, UnsupportedFileFormatError, EmptyLogFileError
        print(f"[!] Could not load logs: {exc}")
        return False
    monitor.ingest_entries(entries)
    print(f"[+] Loaded {len(entries)} entries from '{path}'.")
    return True


def handle_export(monitor: SecurityMonitor) -> None:
    os.makedirs(REPORT_DIR, exist_ok=True)
    fmt = input("Export format (txt/csv/json): ").strip().lower()
    filename = f"sentrylog_report.{fmt}"
    path = os.path.join(REPORT_DIR, filename)
    try:
        ReportExporter.export(monitor, path)
        print(f"[+] Report exported to '{path}'")
    except SentryLogError as exc:
        print(f"[!] Export failed: {exc}")


def main() -> None:
    monitor = SecurityMonitor()
    loaded = False

    while True:
        print_menu()
        choice = input("Select an option: ").strip()

        try:
            if choice == "1":
                raw_lines = generate_sample_logs(40)
                monitor.ingest_raw_lines(raw_lines)
                loaded = True
                print(f"[+] Loaded {len(monitor.logs)} log entries in memory.")

            elif choice == "2":
                loaded = handle_generate_files(monitor) or loaded

            elif choice == "3":
                loaded = handle_load_from_file(monitor) or loaded

            elif choice == "4":
                if not loaded:
                    print("[!] Load logs first (option 1, 2+3).")
                    continue
                monitor.run_detection()
                print(f"[+] Detection complete. {len(monitor.alerts)} alert(s) raised.")

            elif choice == "5":
                if not loaded:
                    print("[!] Load logs first.")
                    continue
                print_dashboard(monitor)

            elif choice == "6":
                if not loaded:
                    print("[!] Load logs first.")
                    continue
                print(monitor.generate_report())

            elif choice == "7":
                if not loaded:
                    print("[!] Load logs first.")
                    continue
                handle_export(monitor)

            elif choice == "8":
                if not monitor.firewall.blocked_ips:
                    print("[i] No IPs currently blocked.")
                else:
                    print("Blocked IPs:")
                    for ip in monitor.firewall.blocked_ips:
                        print(f"  - {ip}")

            elif choice == "9":
                if not loaded:
                    print("[!] Load logs first.")
                    continue
                print(LogAnalytics(monitor).summary_report())

            elif choice == "0":
                print("Exiting SentryLog. Stay safe out there.")
                break

            else:
                print("[!] Invalid option, try again.")

        except SentryLogError as exc:
            # Safety net: any custom SentryLog exception not already handled
            # above is caught here so the menu loop never crashes outright.
            print(f"[!] SentryLog error: {exc}")
        except Exception as exc:  # noqa: BLE001 - top-level guard for a CLI app
            print(f"[!] Unexpected error: {exc}")


if __name__ == "__main__":
    main()
