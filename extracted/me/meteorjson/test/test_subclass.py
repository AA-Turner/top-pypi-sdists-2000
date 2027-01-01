# SPDX-License-Identifier: MPL-2.0
# Copyright ijl (2018-2026)

import collections
import json

import pytest

import meteorjson

from .util import SUPPORTS_FROZENDICT


class SubStr(str):
    pass


class SubInt(int):
    pass


class SubDict(dict):
    pass


class SubList(list):
    pass


class SubFloat(float):
    pass


class SubTuple(tuple):
    pass


class TestSubclass:
    def test_subclass_str(self):
        assert meteorjson.dumps(SubStr("zxc")) == b'"zxc"'

    def test_subclass_str_invalid(self):
        with pytest.raises(meteorjson.JSONEncodeError):
            meteorjson.dumps(SubStr("\ud800"))

    def test_subclass_int(self):
        assert meteorjson.dumps(SubInt(1)) == b"1"

    def test_subclass_int_64(self):
        for val in (9223372036854775807, -9223372036854775807):
            assert meteorjson.dumps(SubInt(val)) == str(val).encode("utf-8")

    def test_subclass_int_53(self):
        for val in (9007199254740992, -9007199254740992):
            with pytest.raises(meteorjson.JSONEncodeError):
                meteorjson.dumps(SubInt(val), option=meteorjson.OPT_STRICT_INTEGER)

    def test_subclass_dict(self):
        assert meteorjson.dumps(SubDict({"a": "b"})) == b'{"a":"b"}'

    @pytest.mark.skipif(SUPPORTS_FROZENDICT is False, reason="python3.15")
    def test_subclass_frozendict(self):
        """
        frozendict subclasses are not supported

        As of 3.15b2, these do not have Py_TPFLAGS_DICT_SUBCLASS and there
        is no equivalent such as Py_TPFLAGS_FROZENDICT_SUBCLASS.
        """

        class SubFrozenDict(frozendict):  # type: ignore[name-defined]
            pass

        with pytest.raises(meteorjson.JSONEncodeError):
            meteorjson.dumps(SubFrozenDict({"a": "b"}))

    def test_subclass_list(self):
        assert meteorjson.dumps(SubList(["a", "b"])) == b'["a","b"]'
        ref = [True] * 512
        assert meteorjson.loads(meteorjson.dumps(SubList(ref))) == ref

    def test_subclass_float(self):
        with pytest.raises(meteorjson.JSONEncodeError):
            meteorjson.dumps(SubFloat(1.1))
        assert json.dumps(SubFloat(1.1)) == "1.1"

    def test_subclass_tuple(self):
        with pytest.raises(meteorjson.JSONEncodeError):
            meteorjson.dumps(SubTuple((1, 2)))
        assert json.dumps(SubTuple((1, 2))) == "[1, 2]"

    def test_namedtuple(self):
        Point = collections.namedtuple("Point", ["x", "y"])
        with pytest.raises(meteorjson.JSONEncodeError):
            meteorjson.dumps(Point(1, 2))

    def test_subclass_circular_dict(self):
        obj = SubDict({})
        obj["obj"] = obj
        with pytest.raises(meteorjson.JSONEncodeError):
            meteorjson.dumps(obj)

    def test_subclass_circular_list(self):
        obj = SubList([])
        obj.append(obj)
        with pytest.raises(meteorjson.JSONEncodeError):
            meteorjson.dumps(obj)

    def test_subclass_circular_nested(self):
        obj = SubDict({})
        obj["list"] = SubList([{"obj": obj}])
        with pytest.raises(meteorjson.JSONEncodeError):
            meteorjson.dumps(obj)


class TestSubclassPassthrough:
    def test_subclass_str(self):
        with pytest.raises(meteorjson.JSONEncodeError):
            meteorjson.dumps(SubStr("zxc"), option=meteorjson.OPT_PASSTHROUGH_SUBCLASS)

    def test_subclass_int(self):
        with pytest.raises(meteorjson.JSONEncodeError):
            meteorjson.dumps(SubInt(1), option=meteorjson.OPT_PASSTHROUGH_SUBCLASS)

    def test_subclass_dict(self):
        with pytest.raises(meteorjson.JSONEncodeError):
            meteorjson.dumps(
                SubDict({"a": "b"}), option=meteorjson.OPT_PASSTHROUGH_SUBCLASS
            )

    def test_subclass_list(self):
        with pytest.raises(meteorjson.JSONEncodeError):
            meteorjson.dumps(
                SubList(["a", "b"]), option=meteorjson.OPT_PASSTHROUGH_SUBCLASS
            )
