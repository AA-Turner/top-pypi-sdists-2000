# SPDX-License-Identifier: MPL-2.0

import sys

import meteorjson
from meteorjson import meteorjson as _extension

# Keep the native extension accessible on the aliased package, too.
meteorjson.orjson = _extension
sys.modules[f"{__name__}.orjson"] = _extension
sys.modules[__name__] = meteorjson
