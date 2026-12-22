"""The settings core for packages built on ddtrace-internal: ``DDConfig`` and ``ValueSource``.

``_core`` stays a verbatim port of dd-trace-py's ``ddtrace.internal.settings._core``. This module is its
public name, so a package can declare its own ``DDConfig`` subclasses and compare value sources.
"""

from ._core import DDConfig, ValueSource

__all__ = ["DDConfig", "ValueSource"]
