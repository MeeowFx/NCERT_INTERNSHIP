"""
SentryLog — A Mini SOC (Security Operations Center) Simulator
================================================================
A modular demo application built to showcase Python fundamentals through
the lens of a cybersecurity log-analysis tool.

Package layout:
    exceptions.py   -> all custom exceptions
    enums_.py       -> Severity enum
    constants.py    -> static lookup dictionaries (ports, signatures)
    models.py       -> LogEntry data class
    detectors.py    -> ThreatDetector base class + subclasses (inheritance/polymorphism)
    tracking.py     -> IPReputationTracker, Firewall
    monitor.py       -> SecurityMonitor orchestrator
    file_io.py      -> CSV/TXT/JSON reading & writing, wrapped in exception handling
    sample_data.py  -> synthetic log generator
    cli.py          -> menu-driven command line front end
"""

__version__ = "2.0.0"
