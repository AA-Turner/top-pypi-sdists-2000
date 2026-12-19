"""Extracted from dd-trace-py (``ddtrace/internal/settings/process_tags.py`` at
DataDog/dd-trace-py@e0553a6ab467e56fa42c10f08bc6cbc37b63af04).
"""

from _ddtrace_internal.settings._core import DDConfig


class ProcessTagsConfig(DDConfig):
    __prefix__ = "dd"

    enabled = DDConfig.v(
        bool,
        "experimental.propagate.process.tags.enabled",
        default=True,
        help="Enables process tags in products payload",
    )


process_tags_config = ProcessTagsConfig()
