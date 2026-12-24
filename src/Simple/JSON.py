# pypurs: raw
import json
import sys

_UNDEFINED = sys.modules.setdefault("_pypurs_foreign_undef", object())


def _reject_const(val):
    raise ValueError(f"Invalid JSON constant: {val}")


def _parseJSON(s):
    return json.loads(s, parse_constant=_reject_const)


_undefined = _UNDEFINED


def _clean_undefined(v):
    if isinstance(v, dict):
        return {k: _clean_undefined(val) for k, val in v.items() if val is not _UNDEFINED}
    if isinstance(v, list):
        return [None if x is _UNDEFINED else _clean_undefined(x) for x in v]
    return v


def _unsafeStringify(v):
    return json.dumps(_clean_undefined(v), separators=(",", ":"), ensure_ascii=False)
