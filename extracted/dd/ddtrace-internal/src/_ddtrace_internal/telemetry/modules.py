"""Extracted from dd-trace-py (``ddtrace/internal/telemetry/modules.py`` at
DataDog/dd-trace-py@e0553a6ab467e56fa42c10f08bc6cbc37b63af04).
"""

import sys


def get_newly_imported_modules(already_imported: set[str]) -> set[str]:
    latest_modules = set(sys.modules.keys())
    new_modules = latest_modules - already_imported
    already_imported.update(latest_modules)
    return new_modules
