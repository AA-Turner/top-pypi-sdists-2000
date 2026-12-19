"""Extracted from dd-trace-py (``ddtrace/internal/hostname.py`` at
DataDog/dd-trace-py@e0553a6ab467e56fa42c10f08bc6cbc37b63af04).
"""

import socket

from _ddtrace_internal.settings import env


_hostname = env.get("DD_HOSTNAME", "")


def get_hostname() -> str:
    global _hostname
    if not _hostname:
        _hostname = socket.gethostname()
    return _hostname


def _reset() -> None:
    global _hostname
    _hostname = ""
