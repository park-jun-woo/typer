# ff:func feature=typing type=util control=sequence
# ff:what Extract the values from a Literal type annotation
from typing import Any, get_args


def literal_values(type_: type[Any]) -> tuple[Any, ...]:
    return get_args(type_)
