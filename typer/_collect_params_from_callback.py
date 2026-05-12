# ff:func feature=core type=util control=iteration dimension=1
# ff:what Collect click params, convertors, and context param name from a callback
from collections.abc import Callable
from typing import Any

import click

from .get_click_param import get_click_param
from .lenient_issubclass import lenient_issubclass
from .utils import get_params_from_function


def _collect_params_from_callback(
    callback: Callable[..., Any],
) -> tuple[list[click.Argument | click.Option], dict[str, Any], str | None]:
    params: list[click.Argument | click.Option] = []
    convertors: dict[str, Any] = {}
    context_param_name = None
    parameters = get_params_from_function(callback)
    for param_name, param in parameters.items():
        if lenient_issubclass(param.annotation, click.Context):
            context_param_name = param_name
            continue
        click_param, convertor = get_click_param(param)
        if convertor:
            convertors[param_name] = convertor
        params.append(click_param)
    return params, convertors, context_param_name
