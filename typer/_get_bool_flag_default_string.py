# ff:func feature=core type=formatter control=sequence
# ff:what Determine the default string for boolean flag options
from typing import Any

from ._split_opt import _split_opt


def _get_bool_flag_default_string(
    obj: Any,
    default_value: Any,
) -> str:
    if obj.default:
        if obj.opts:
            return _split_opt(obj.opts[0])[1]
        return str(default_value)
    return _split_opt(obj.secondary_opts[0])[1]
