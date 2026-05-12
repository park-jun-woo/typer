# ff:func feature=core type=util control=sequence
# ff:what get_param_callback
import sys
from collections.abc import Callable
from functools import update_wrapper
from typing import Any

import click

from ._resolve_callback_params import _resolve_callback_params

_original_except_hook = sys.excepthook
_typer_developer_exception_attr_name = "__typer_developer_exception__"


def get_param_callback(
    *,
    callback: Callable[..., Any] | None = None,
    convertor: Callable[..., Any] | None = None,
) -> Callable[..., Any] | None:
    if not callback:
        return None
    ctx_name, click_param_name, value_name = _resolve_callback_params(callback)

    def wrapper(ctx: click.Context, param: click.Parameter, value: Any) -> Any:
        use_params: dict[str, Any] = {}
        if ctx_name:
            use_params[ctx_name] = ctx
        if click_param_name:
            use_params[click_param_name] = param
        if value_name:
            use_value = convertor(value) if convertor else value
            use_params[value_name] = use_value
        return callback(**use_params)

    update_wrapper(wrapper, callback)
    return wrapper
