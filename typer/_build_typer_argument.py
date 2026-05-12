# ff:func feature=core type=util control=sequence
# ff:what Build a TyperArgument from parameter info, convertor, and resolved types
from typing import Any

import click

from .core import TyperArgument
from .get_param_callback import get_param_callback
from .get_param_completion import get_param_completion
from .models import (
    ArgumentInfo,
    ParamMeta,
)


def _build_typer_argument(
    *,
    param: ParamMeta,
    parameter_info: ArgumentInfo,
    parameter_type: Any,
    is_list: bool,
    required: bool,
    default_value: Any,
    convertor: Any,
) -> tuple[click.Argument, Any]:
    param_decls = [param.name]
    nargs = None
    if is_list:
        nargs = -1
    return (
        TyperArgument(
            param_decls=param_decls,
            type=parameter_type,
            required=required,
            nargs=nargs,
            show_default=parameter_info.show_default,
            show_choices=parameter_info.show_choices,
            show_envvar=parameter_info.show_envvar,
            help=parameter_info.help,
            hidden=parameter_info.hidden,
            default=default_value,
            callback=get_param_callback(
                callback=parameter_info.callback, convertor=convertor
            ),
            metavar=parameter_info.metavar,
            expose_value=parameter_info.expose_value,
            is_eager=parameter_info.is_eager,
            envvar=parameter_info.envvar,
            shell_complete=parameter_info.shell_complete,
            autocompletion=get_param_completion(parameter_info.autocompletion),
            rich_help_panel=parameter_info.rich_help_panel,
        ),
        convertor,
    )
