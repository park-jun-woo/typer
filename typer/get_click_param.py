# ff:func feature=core type=util control=sequence
# ff:what get_click_param
import sys
from typing import Any

import click

from ._build_typer_argument import _build_typer_argument
from ._extract_param_defaults import _extract_param_defaults
from ._make_option_result import _make_option_result
from ._resolve_main_type import _resolve_main_type
from .determine_type_convertor import determine_type_convertor
from .generate_list_convertor import generate_list_convertor
from .generate_tuple_convertor import generate_tuple_convertor
from .models import (
    ArgumentInfo,
    OptionInfo,
    ParamMeta,
)

_original_except_hook = sys.excepthook
_typer_developer_exception_attr_name = "__typer_developer_exception__"


def get_click_param(
    param: ParamMeta,
) -> tuple[click.Argument | click.Option, Any]:
    default_value, required, parameter_info = _extract_param_defaults(param)
    annotation: Any
    if param.annotation is not param.empty:
        annotation = param.annotation
    else:
        annotation = str
    main_type, is_list, is_tuple, parameter_type = _resolve_main_type(
        annotation=annotation,
        parameter_info=parameter_info,
    )
    convertor = determine_type_convertor(main_type)
    if is_list:
        convertor = generate_list_convertor(
            convertor=convertor, default_value=default_value
        )
    if is_tuple:
        convertor = generate_tuple_convertor(main_type.__args__)
    if isinstance(parameter_info, OptionInfo):
        return _make_option_result(
            param=param,
            parameter_info=parameter_info,
            parameter_type=parameter_type,
            main_type=main_type,
            is_list=is_list,
            required=required,
            default_value=default_value,
            convertor=convertor,
        )
    elif isinstance(parameter_info, ArgumentInfo):
        return _build_typer_argument(
            param=param,
            parameter_info=parameter_info,
            parameter_type=parameter_type,
            is_list=is_list,
            required=required,
            default_value=default_value,
            convertor=convertor,
        )
    raise AssertionError("A click.Parameter should be returned")  # pragma: no cover
