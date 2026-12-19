from __future__ import annotations

import math
from typing import TYPE_CHECKING, Any, SupportsFloat, cast

if TYPE_CHECKING:
    from collections.abc import Callable, Mapping
    from contextvars import ContextVar

type _Send = Callable[[dict[str, Any]], None]
type _Storage = ContextVar[dict[str, str | int] | None]

_slot: tuple[_Send, _Storage] | None = None


def configure(send_message: _Send, storage: _Storage) -> None:
    global _slot  # noqa: PLW0603
    _slot = (send_message, storage)


def send_metric(
    name: str,
    value: int | float,
    attributes: Mapping[str, str] | None = None,
) -> None:
    """Send a custom metric for the current invocation, if IPC is active."""
    if (slot := _slot) is None:
        return
    try:
        send_message, storage = slot
        ctx = storage.get()
        if not ctx or not ctx.get("requestId"):
            return
        raw = cast("object", value)
        if not isinstance(raw, SupportsFloat):
            return
        number = float(raw)
        if not math.isfinite(number):
            return
        metric: dict[str, object] = {"name": str(name), "value": number}
        if attributes is not None:
            metric["attributes"] = {
                str(k): str(v) for k, v in attributes.items()
            }
        payload = {
            "context": {
                "invocationId": ctx["invocationId"],
                "requestId": ctx["requestId"],
            },
            "metric": metric,
        }
        send_message({"type": "custom-metric", "payload": payload})
    except Exception:
        return
