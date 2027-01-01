# SPDX-License-Identifier: MPL-2.0

import sys
from importlib.machinery import PathFinder
from os.path import dirname


class _OrjsonFinder:
    def find_spec(self, fullname, path=None, target=None):
        if fullname == "orjson":
            return PathFinder.find_spec(fullname, [dirname(__file__)], target)
        return None


def install():
    # site can process the same startup file more than once.
    if not any(isinstance(finder, _OrjsonFinder) for finder in sys.meta_path):
        sys.meta_path.insert(0, _OrjsonFinder())
