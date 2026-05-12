# ff:func feature=utils type=resolver control=sequence
# ff:what Process Annotated-style Typer parameter annotations into ParameterInfo
import inspect
from copy import copy
from typing import cast

from .annotated_param_with_default_value_error import (
    AnnotatedParamWithDefaultValueError,
)
from .mixed_annotated_and_default_style_error import (
    MixedAnnotatedAndDefaultStyleError,
)
from .models import OptionInfo, ParameterInfo


def _handle_typer_annotations(
    param: inspect.Parameter,
    typer_annotations: list[ParameterInfo],
) -> ParameterInfo:
    [parameter_info] = typer_annotations

    if isinstance(param.default, ParameterInfo):
        raise MixedAnnotatedAndDefaultStyleError(
            argument_name=param.name,
            annotated_param_type=type(parameter_info),
            default_param_type=type(param.default),
        )

    parameter_info = copy(parameter_info)

    if isinstance(parameter_info, OptionInfo) and parameter_info.default is not ...:
        parameter_info.param_decls = (
            cast(str, parameter_info.default),
            *(parameter_info.param_decls or ()),
        )
        parameter_info.default = ...

    if parameter_info.default is not ...:
        raise AnnotatedParamWithDefaultValueError(
            param_type=type(parameter_info),
            argument_name=param.name,
        )
    if param.default is not param.empty:
        parameter_info.default = param.default

    return parameter_info
