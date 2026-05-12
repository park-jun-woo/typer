# ff:func feature=core type=util control=iteration dimension=1
# ff:what Resolve ctx, click_param, and value names from callback parameters
from collections.abc import Callable
from typing import Any

import click

from ._assign_untyped_params import _assign_untyped_params
from .lenient_issubclass import lenient_issubclass
from .utils import get_params_from_function


def _resolve_callback_params(
    callback: Callable[..., Any],
) -> tuple[str | None, str | None, str | None]:
    parameters = get_params_from_function(callback)
    ctx_name = None
    click_param_name = None
    untyped_names: list[str] = []
    for param_name, param_sig in parameters.items():
        if lenient_issubclass(param_sig.annotation, click.Context):
            ctx_name = param_name
        elif lenient_issubclass(param_sig.annotation, click.Parameter):
            click_param_name = param_name
        else:
            untyped_names.append(param_name)
    value_name = untyped_names.pop() if untyped_names else None
    ctx_name, click_param_name = _assign_untyped_params(
        untyped_names=untyped_names,
        ctx_name=ctx_name,
        click_param_name=click_param_name,
    )
    return ctx_name, click_param_name, value_name
