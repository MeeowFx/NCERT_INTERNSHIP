"""
Custom exception hierarchy for SentryLog.

Grouping exceptions under one base class (SentryLogError) means callers can
catch the whole family with a single except clause, or catch a specific
subtype when they need to react differently.
"""


class SentryLogError(Exception):
    """Base class for every exception raised by SentryLog."""
    pass


# ---------- parsing errors ----------

class InvalidLogFormatError(SentryLogError):
    """Raised when a raw log line/row cannot be parsed into a LogEntry."""
    pass


class UnknownServiceError(SentryLogError):
    """Raised when a port has no mapped service and strict mode is on."""
    pass


# ---------- file handling errors ----------

class LogFileNotFoundError(SentryLogError):
    """Raised when a requested log file does not exist on disk."""
    pass


class UnsupportedFileFormatError(SentryLogError):
    """Raised when a file extension isn't one SentryLog knows how to read/write."""
    pass


class EmptyLogFileError(SentryLogError):
    """Raised when a log file exists but contains no usable rows."""
    pass


class ReportExportError(SentryLogError):
    """Raised when writing a report to disk fails for any reason."""
    pass
