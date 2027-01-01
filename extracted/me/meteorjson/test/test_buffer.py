# SPDX-License-Identifier: MPL-2.0
# Copyright ijl (2025)

import os

import pytest

import meteorjson

METEORJSON_RUNNER_MEMORY_GIB = os.getenv("METEORJSON_RUNNER_MEMORY_GIB", "")


@pytest.mark.skipif(
    not METEORJSON_RUNNER_MEMORY_GIB,
    reason="METEORJSON_RUNNER_MEMORY_GIB not defined",
)
def test_memory_loads():
    buffer_factor = 12
    segment = "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"
    size = (
        (int(METEORJSON_RUNNER_MEMORY_GIB) * 1024 * 1024 * 1024)
        // buffer_factor
        // len(segment)
    )
    doc = "".join(segment for _ in range(size))
    with pytest.raises(meteorjson.JSONDecodeError) as exc_info:
        _ = meteorjson.loads(doc)
    assert (
        str(exc_info.value)
        == "Not enough memory to allocate buffer for parsing: line 1 column 1 (char 0)"
    )
