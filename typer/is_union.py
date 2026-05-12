# ff:func feature=typing type=util control=sequence
# ff:what Check if a type annotation is a Union type
import types
from typing import Any, Union


def is_union(tp: type[Any] | None) -> bool:
    return tp is Union or tp is types.UnionType  # noqa: E721
