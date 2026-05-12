# ff:func feature=typing type=util control=sequence
# ff:what Check if a type annotation is a Callable type
from collections.abc import Callable
from typing import Any, get_origin


def is_callable_type(type_: type[Any]) -> bool:
    return type_ is Callable or get_origin(type_) is Callable
