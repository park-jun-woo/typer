# ff:func feature=models type=util control=sequence
# ff:what Create a DefaultPlaceholder to track overwritten default values
from typing import TypeVar

from .default_placeholder import DefaultPlaceholder

DefaultType = TypeVar("DefaultType")


def Default(value: DefaultType) -> DefaultType:
    """
    You shouldn't use this function directly.

    It's used internally to recognize when a default value has been overwritten, even
    if the new value is `None`.
    """
    return DefaultPlaceholder(value)  # type: ignore
