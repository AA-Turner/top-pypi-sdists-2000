"""Extracted from dd-trace-py (``ddtrace/internal/utils/formats.py`` at
DataDog/dd-trace-py@e349184aa210a72427e9a58ff51b6a9f1dad962f). Only ``asbool``, ``parse_tags_str`` and
``get_test_session_token`` are ported here.
"""

from typing import Optional
from typing import Union

from _ddtrace_internal.settings import env

from ..compat import ensure_text


def asbool(value: Union[str, bool, None]) -> bool:
    """Convert the given String to a boolean object.

    Accepted values are `True` and `1`.
    """
    if value is None:
        return False

    if isinstance(value, bool):
        return value

    return value.lower() in ("true", "1")


def parse_tags_str(tags_str: Optional[str], sep: Optional[str] = None) -> dict[str, str]:
    """
    Parses a string containing key-value pairs and returns a dictionary.
    Key-value pairs are delimited by ':', and pairs are separated by whitespace, comma, OR BOTH.

    This implementation aligns with the way tags are parsed by the Agent and other Datadog SDKs

    :param tags_str: A string of the above form to parse tags from.
    :param sep: An explicit pair separator to use instead of auto-detecting one. Callers whose
        values may themselves contain whitespace (and no comma) should pass "," here to avoid an
        incorrect whitespace-based split.
    :return: A dict containing the tags that were parsed.
    """
    res: dict[str, str] = {}
    if not tags_str:
        return res
    # falling back to comma as separator
    sep = sep if sep is not None else ("," if "," in tags_str else " ")

    for tag in tags_str.split(sep):
        tag = tag.strip()
        if not tag:
            # skip empty tags
            continue
        elif ":" in tag:
            # if tag contains a colon, split on the first colon
            key, val = tag.split(":", 1)
        else:
            # if tag does not contain a colon, use the whole string as the key
            key, val = tag, ""
        key, val = key.strip(), val.strip()
        if key:
            # only add the tag if the key is not empty
            res[key] = val
    return res


def get_test_session_token() -> Optional[str]:
    """Resolve the dd-apm-test-agent session token from the environment.

    Reads the token from the canonical ``_DD_TRACE_WRITER_ADDITIONAL_HEADERS`` env var
    (the ``X-Datadog-Test-Session-Token`` header that the trace writer, Remote Config
    client, and telemetry worker all forward via ``Endpoint.test_token``); returns
    ``None`` when unset. Extracted here so callers share one parse, and so Remote Config
    and telemetry can resolve the token without importing the trace writer module (which
    drags in ``settings.asm`` — an unnecessary coupling on their runtime paths).
    """
    additional_headers = env.get("_DD_TRACE_WRITER_ADDITIONAL_HEADERS")
    if not additional_headers:
        return None
    return parse_tags_str(additional_headers).get("X-Datadog-Test-Session-Token")
