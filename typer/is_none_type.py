# ff:func feature=typing type=util control=iteration dimension=1
# ff:what Check if a type is a None type variant
from typing import Any, Literal

NoneType = None.__class__

NONE_TYPES: tuple[Any, Any, Any] = (None, NoneType, Literal[None])


def is_none_type(type_: Any) -> bool:
    for none_type in NONE_TYPES:
        if type_ is none_type:
            return True
    return False
