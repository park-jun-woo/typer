# ff:func feature=core type=util control=sequence
# ff:what lenient_issubclass
import sys
from typing import Any

from .models import (
    AnyType,
)

_original_except_hook = sys.excepthook
_typer_developer_exception_attr_name = "__typer_developer_exception__"


def lenient_issubclass(cls: Any, class_or_tuple: AnyType | tuple[AnyType, ...]) -> bool:
    return isinstance(cls, type) and issubclass(cls, class_or_tuple)
