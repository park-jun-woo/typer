# ff:func feature=core type=util control=sequence
# ff:what determine_type_convertor
import sys
from collections.abc import Callable
from enum import Enum
from pathlib import Path
from typing import Any

from .generate_enum_convertor import generate_enum_convertor
from .lenient_issubclass import lenient_issubclass
from .param_path_convertor import param_path_convertor

_original_except_hook = sys.excepthook
_typer_developer_exception_attr_name = "__typer_developer_exception__"


def determine_type_convertor(type_: Any) -> Callable[[Any], Any] | None:
    convertor: Callable[[Any], Any] | None = None
    if lenient_issubclass(type_, Path):
        convertor = param_path_convertor
    if lenient_issubclass(type_, Enum):
        convertor = generate_enum_convertor(type_)
    return convertor
