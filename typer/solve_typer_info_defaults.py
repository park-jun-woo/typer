# ff:func feature=core type=util control=iteration dimension=1
# ff:what solve_typer_info_defaults
import sys
from typing import Any

from ._resolve_typer_info_value import _resolve_typer_info_value
from .models import (
    TyperInfo,
)
from .solve_typer_info_help import solve_typer_info_help

_original_except_hook = sys.excepthook
_typer_developer_exception_attr_name = "__typer_developer_exception__"


def solve_typer_info_defaults(typer_info: TyperInfo) -> TyperInfo:
    values: dict[str, Any] = {}
    for name, value in typer_info.__dict__.items():
        values[name] = _resolve_typer_info_value(
            name=name, value=value, typer_info=typer_info
        )
    values["help"] = solve_typer_info_help(typer_info)
    return TyperInfo(**values)
