"""Parsing helpers for configuration values.

Extracted from dd-trace-py (``ddtrace/internal/utils/formats.py`` at
DataDog/dd-trace-py@ecd81cb2f51e6af73d15225c6292bdac1fadf07d). Only ``asbool`` is ported; the
rest of the original module imports compiled code (``ddtrace.internal.native``) and stays in
dd-trace-py.
"""

from typing import Union


def asbool(value: Union[str, bool, None]) -> bool:
    """Convert the given String to a boolean object.

    Accepted values are `True` and `1`.
    """
    if value is None:
        return False

    if isinstance(value, bool):
        return value

    return value.lower() in ("true", "1")
