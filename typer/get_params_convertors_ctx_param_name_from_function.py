# ff:func feature=core type=util control=sequence
# ff:what get_params_convertors_ctx_param_name_from_function
import sys
from collections.abc import Callable
from typing import Any

import click

from ._collect_params_from_callback import _collect_params_from_callback

_original_except_hook = sys.excepthook
_typer_developer_exception_attr_name = "__typer_developer_exception__"


def get_params_convertors_ctx_param_name_from_function(
    callback: Callable[..., Any] | None,
) -> tuple[list[click.Argument | click.Option], dict[str, Any], str | None]:
    if callback:
        return _collect_params_from_callback(callback)
    return [], {}, None
