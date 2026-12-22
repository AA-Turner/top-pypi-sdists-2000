"""Standard library modules as ddtrace-internal imported them, before the application could patch them.

``_unpatched`` stays a verbatim port of dd-trace-py's ``ddtrace.internal._unpatched``. This module is its
public name. ``threading`` is the module object that ``_unpatched`` keeps when ddtrace-internal is first
imported. dd-trace-py imports this module first and keeps it during module cloning. Thus its ``_active`` and
``_limbo`` maps continue to show the native threads after the application imports its own ``threading``
and gevent patches it.
"""

from ._unpatched import _threading as threading

__all__ = ["threading"]
