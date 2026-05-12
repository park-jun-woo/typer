# ff:func feature=core type=util control=sequence
# ff:what Build a TyperOption from parameter info, convertor, and resolved types
from typing import Any

import click

from .core import TyperOption
from .get_command_name import get_command_name
from .get_param_callback import get_param_callback
from .get_param_completion import get_param_completion
from .models import (
    OptionInfo,
    ParamMeta,
)


def _build_typer_option(
    *,
    param: ParamMeta,
    parameter_info: OptionInfo,
    parameter_type: Any,
    main_type: Any,
    is_list: bool,
    is_flag: bool | None,
    required: bool,
    default_value: Any,
    convertor: Any,
) -> tuple[click.Option, Any]:
    default_option_name = get_command_name(param.name)
    if is_flag:
        default_option_declaration = (
            f"--{default_option_name}/--no-{default_option_name}"
        )
    else:
        default_option_declaration = f"--{default_option_name}"
    param_decls = [param.name]
    if parameter_info.param_decls:
        param_decls.extend(parameter_info.param_decls)
    else:
        param_decls.append(default_option_declaration)
    return (
        TyperOption(
            param_decls=param_decls,
            show_default=parameter_info.show_default,
            prompt=parameter_info.prompt,
            confirmation_prompt=parameter_info.confirmation_prompt,
            prompt_required=parameter_info.prompt_required,
            hide_input=parameter_info.hide_input,
            is_flag=is_flag,
            multiple=is_list,
            count=parameter_info.count,
            allow_from_autoenv=parameter_info.allow_from_autoenv,
            type=parameter_type,
            help=parameter_info.help,
            hidden=parameter_info.hidden,
            show_choices=parameter_info.show_choices,
            show_envvar=parameter_info.show_envvar,
            required=required,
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
