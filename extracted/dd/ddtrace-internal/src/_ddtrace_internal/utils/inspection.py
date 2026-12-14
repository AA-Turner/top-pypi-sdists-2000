"""Resolve the on-disk origin of code objects.

Extracted from dd-trace-py (``ddtrace/internal/utils/inspection.py`` at
DataDog/dd-trace-py@8918a5a38599a9a506c8d4b196511f270dd4e7fa). Only
``resolved_code_origin`` and its helper ``_filename_to_resolved_path`` are
ported; the rest of the original module depends on dd-trace-py internals and
stays there.
"""

from pathlib import Path
from types import CodeType

from _ddtrace_internal.utils.cache import cached


@cached(maxsize=4 << 10)
def _filename_to_resolved_path(filename: str) -> Path:
    return Path(filename).resolve()


def resolved_code_origin(code: CodeType) -> Path:
    return _filename_to_resolved_path(code.co_filename)
