# ff:func feature=typing type=util control=sequence
# ff:what Check if a type annotation is a Literal type
from typing import Any, Literal, get_origin


def is_literal_type(type_: type[Any]) -> bool:
    return get_origin(type_) is Literal
