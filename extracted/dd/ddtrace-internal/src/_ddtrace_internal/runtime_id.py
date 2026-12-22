"""The process identity the products report: ``get_runtime_id`` and ``get_process_role``.

``_runtime_id`` stays a verbatim port of dd-trace-py's ``ddtrace.internal._runtime_id``. This module is the
public name of those two functions, so a package can tag what it sends with the same identity.
"""

from ._runtime_id import get_process_role, get_runtime_id

__all__ = ["get_process_role", "get_runtime_id"]
