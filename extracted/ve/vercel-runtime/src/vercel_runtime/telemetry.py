"""Primitives for reporting OpenTelemetry spans to Vercel tracing.

The runtime does not depend on OpenTelemetry. An SDK integration (such as
``vercel.otel`` from the ``vercel-otel`` package) encodes finished spans as
OTLP/JSON and passes them to `report_spans`, and parents request spans to
the platform's root span from `get_root_span_context`, the same split as
the Node.js runtime and ``@vercel/otel``.
"""

from __future__ import annotations

import dataclasses
import re
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from collections.abc import Callable, Mapping
    from contextvars import ContextVar

type _Send = Callable[[dict[str, Any]], None]
type _Storage = ContextVar[dict[str, str | int] | None]

TRACE_ID_HEADER = "x-vercel-internal-trace-id"
SPAN_ID_HEADER = "x-vercel-internal-span-id"

_TRACE_ID_RE = re.compile(r"[0-9a-f]{32}")
_SPAN_ID_RE = re.compile(r"[0-9a-f]{16}")

_slot: tuple[_Send, _Storage] | None = None


def configure(send_message: _Send, storage: _Storage) -> None:
    global _slot  # noqa: PLW0603
    _slot = (send_message, storage)


def _parse_id(value: str | None, pattern: re.Pattern[str]) -> str | None:
    if value is None:
        return None
    value = value.strip().lower()
    if not pattern.fullmatch(value) or not value.strip("0"):
        return None
    return value


def root_span_fields(
    trace_id: str | None,
    span_id: str | None,
) -> dict[str, str]:
    """Return the request context fields for the platform's root span.

    Empty unless both IDs are valid, non-zero, lower-case hex.
    """
    parsed_trace_id = _parse_id(trace_id, _TRACE_ID_RE)
    parsed_span_id = _parse_id(span_id, _SPAN_ID_RE)
    if parsed_trace_id is None or parsed_span_id is None:
        return {}
    return {"traceId": parsed_trace_id, "spanId": parsed_span_id}


@dataclasses.dataclass(frozen=True, slots=True)
class RootSpanContext:
    """The platform's root span for a request.

    Part of the contract with OpenTelemetry integrations in other packages
    (such as ``vercel.otel``), which read these fields by name.
    """

    trace_id: str
    """The trace ID, as 32 lower-case hex digits."""
    span_id: str
    """The span ID, as 16 lower-case hex digits."""


def get_root_span_context() -> RootSpanContext | None:
    """Return the platform's root span for the current request.

    ``None`` outside a request, without IPC, or when the platform sent no
    valid IDs.
    """
    if (slot := _slot) is None:
        return None
    ctx = slot[1].get()
    if not ctx:
        return None
    trace_id = ctx.get("traceId")
    span_id = ctx.get("spanId")
    if not isinstance(trace_id, str) or not isinstance(span_id, str):
        return None
    return RootSpanContext(trace_id=trace_id, span_id=span_id)


def report_spans(payload: Mapping[str, Any]) -> None:
    """Send OTLP/JSON spans to Vercel tracing for the current request.

    ``payload`` is an OTLP/JSON ``ExportTraceServiceRequest`` (with
    ``resourceSpans``). It is sent as one ``otel-spans`` IPC message tagged
    with the current request. Does nothing outside a request or without IPC,
    and never raises.
    """
    if (slot := _slot) is None:
        return
    try:
        send_message, storage = slot
        ctx = storage.get()
        if not ctx:
            return
        message_payload = dict(payload)
        message_payload["context"] = {"requestId": ctx["requestId"]}
        send_message({"type": "otel-spans", "payload": message_payload})
    except Exception:
        return
