"""Extracted from dd-trace-py (``ddtrace/internal/native_exceptions.py`` at
DataDog/dd-trace-py@e0553a6ab467e56fa42c10f08bc6cbc37b63af04).

Python helpers for errors raised by the native extension.

Plain Python, so it lives outside ``ddtrace/internal/native/``, which holds only compiled code and moves to the
ddtrace-native package as is.
"""


def is_panic_exception(exc: BaseException) -> bool:
    """Check whether exc is a pyo3_runtime.PanicException raised by a Rust panic."""
    cls = type(exc)
    return cls.__module__ == "pyo3_runtime" and cls.__name__ == "PanicException"


def is_recoverable_error(exc: BaseException) -> bool:
    """Check whether exc is an Exception or a Rust panic.

    A panic is a BaseException, so `except Exception` lets it through. Code that must
    survive errors from native calls, such as a background thread loop, catches both
    and re-raises anything else (SystemExit, KeyboardInterrupt, ...).
    """
    return isinstance(exc, Exception) or is_panic_exception(exc)
