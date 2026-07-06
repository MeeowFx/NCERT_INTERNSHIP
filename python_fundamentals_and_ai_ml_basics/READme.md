# SentryLog - Project Summary

A mini SOC (Security Operations Center) simulator built to demonstrate core Python
fundamentals - data types, lists, dictionaries, comprehensions, functions, OOP,
file handling, and exception handling - wrapped in a believable cybersecurity
application rather than toy examples.

---

## 1. Concept

**SentryLog** ingests log entries (from memory or from `.txt`/`.csv` files), runs
them through a set of pluggable threat detectors (SQLi, XSS, path traversal,
brute force, port scanning), tracks IP reputation, auto-blocks high-risk IPs via
a firewall, and generates reports in `.txt`, `.csv`, or `.json`.

---

## 2. Python Concepts -> Where They Live

| Concept | Where |
|---|---|
| Core data types (`str`, `int`, `float`, `bool`) | `LogEntry` attributes |
| Tuple | `LogEntry.connection` -> `(ip, port)` |
| Lists | `logs`, `detectors`, `blocked_ips`, `alerts` |
| Dictionaries | `PORT_SERVICES`, `THREAT_SIGNATURES`, `IPReputationTracker._scores` |
| List comprehension | `high_risk_logs()` |
| Set comprehension | `unique_ips()` |
| Dict comprehension | `service_traffic_summary()` |
| User-defined functions | `generate_sample_logs()`, `print_dashboard()`, `main()` |
| Classes & encapsulation | `IPReputationTracker`, `Firewall` (private `_scores`/state, accessed via methods) |
| Inheritance & polymorphism | `ThreatDetector` base class -> 5 subclasses, called uniformly via `.detect()` |
| Enums | `Severity`, `FileFormat` |
| `@classmethod` | `LogEntry.from_raw_string()`, `LogEntry.from_csv_row()` |
| `@staticmethod` | `LogEntry.lookup_service()` |
| `@property` | `LogEntry.severity`, `LogEntry.connection` |
| Dunder methods | `__repr__`, `__lt__`, `__eq__` on `LogEntry` |
| Custom exceptions | `SentryLogError` hierarchy (see below) |
| File handling | `LogFileReader`, `ReportExporter`, `SampleLogWriter` (TXT, CSV, JSON) |

---

## 3. Evolution

1. **v1 - Single file** (`sentrylog.py`)
   Everything - enums, models, detectors, tracker, firewall, monitor, sample
   data, CLI - in one script, to get the design working end to end quickly.

2. **v2 - Modular package** (`sentrylog_project/`)
   Split into a proper package once the design was proven, and added real
   file I/O (reading logs from `.txt`/`.csv`, exporting reports to
   `.txt`/`.csv`/`.json`) with a dedicated custom exception hierarchy wrapping
   every disk operation.

---

## 4. Final Project Structure

```
sentrylog_project/
├── main.py                  # entry point -> python3 main.py
└── sentrylog/
    ├── __init__.py
    ├── exceptions.py         # SentryLogError + subclasses
    ├── enums_.py             # Severity, FileFormat
    ├── constants.py          # PORT_SERVICES, THREAT_SIGNATURES, CSV field lists
    ├── models.py             # LogEntry
    ├── detectors.py          # ThreatDetector + 5 subclasses
    ├── tracking.py           # IPReputationTracker, Firewall
    ├── monitor.py            # SecurityMonitor (orchestrator)
    ├── file_io.py            # LogFileReader, ReportExporter, SampleLogWriter
    ├── sample_data.py        # synthetic log generator
    └── cli.py                # menu-driven front end
```

### Exception hierarchy

```
SentryLogError
├── InvalidLogFormatError       # bad TXT line / CSV row
├── UnknownServiceError         # unmapped port in strict mode
├── LogFileNotFoundError        # missing file / permission denied
├── UnsupportedFileFormatError  # extension isn't .txt/.csv/.json
├── EmptyLogFileError           # file exists but has no usable rows
└── ReportExportError           # failure writing a report to disk
```

Every file operation in `file_io.py` is wrapped in `try/except`, translating
raw `OSError`/`PermissionError`/`csv.Error` into one of the exceptions above,
so the CLI never crashes on bad input.

---

## 5. Recommended Build Order (if writing solo)

Bottom-up - no-dependency pieces first, integration last:

1. `exceptions.py` - no dependencies
2. `enums_.py` - no dependencies
3. `constants.py` - pure data
4. `models.py` (`LogEntry`) - depends on 1–3
   **Checkpoint:** manually construct and print a `LogEntry` in a shell.
5. `detectors.py` - depends on `models.py`; build one subclass fully before copying the pattern
6. `tracking.py` (`IPReputationTracker`, `Firewall`) - independent, can be done alongside step 5
7. `monitor.py` (`SecurityMonitor`) - the integration point, imports everything above
   **Checkpoint:** ingest hardcoded raw strings, run detection, print a report - no files, no CLI.
8. `sample_data.py` - write once step 7's in-memory path works
9. `file_io.py` - write once parsing logic is already trusted; file I/O bugs are harder to debug than in-memory bugs
10. `cli.py` + `main.py` - last; it's a thin shell over already-tested logic

Rule of thumb: actually run something at each checkpoint (after 4, 7, and 9) rather than writing several files blind.

---

## 6. Testing Performed

- Ran the full pipeline (generate -> ingest -> detect -> report) with `python3 -c` smoke tests
- Verified TXT and CSV ingestion both parse correctly into identical `LogEntry` objects
- Verified export to all three report formats (`.txt`, `.csv`, `.json`)
- Verified all three custom exceptions raise correctly:
  - `LogFileNotFoundError` on a missing file
  - `UnsupportedFileFormatError` on a `.bad` extension
  - `EmptyLogFileError` on a valid-but-empty file
- Compiled every module with `py_compile` to confirm no syntax/import errors

---

## 7. Possible Next Steps

- `tests/` folder with a pytest suite covering detectors, file I/O, and exception paths
- `argparse`-based non-interactive CLI mode (e.g. `python3 main.py --input logs.csv --export report.json`)
- Config file (`.ini`/`.yaml`) for thresholds (`AUTO_BLOCK_THRESHOLD`, `FAILED_LOGIN_THRESHOLD`, etc.) instead of hardcoded class constants
- A `--strict` mode that raises `UnknownServiceError` instead of silently returning `"Unknown"` for unmapped ports