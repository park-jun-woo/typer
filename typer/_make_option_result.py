# ff:func feature=core type=util control=sequence
# ff:what Resolve flag state and build a TyperOption result
from typing import Any

import click

from ._build_typer_option import _build_typer_option
from .models import (
    OptionInfo,
    ParamMeta,
)


def _make_option_result(
    *,
    param: ParamMeta,
    parameter_info: OptionInfo,
    parameter_type: Any,
    main_type: Any,
    is_list: bool,
    required: bool,
    default_value: Any,
    convertor: Any,
) -> tuple[click.Option, Any]:
    is_flag = None
    if main_type is bool:
        is_flag = True
        parameter_type = None
    return _build_typer_option(
        param=param,
        parameter_info=parameter_info,
        parameter_type=parameter_type,
        main_type=main_type,
        is_list=is_list,
        is_flag=is_flag,
        required=required,
        default_value=default_value,
        convertor=convertor,
    )
