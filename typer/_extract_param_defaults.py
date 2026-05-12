# ff:func feature=core type=util control=sequence
# ff:what Extract default value, required flag, and parameter info from a ParamMeta
from typing import Any

from .models import (
    ArgumentInfo,
    OptionInfo,
    ParameterInfo,
    ParamMeta,
    Required,
)


def _extract_param_defaults(
    param: ParamMeta,
) -> tuple[Any, bool, ParameterInfo]:
    default_value = None
    required = False
    if isinstance(param.default, ParameterInfo):
        parameter_info = param.default
        if parameter_info.default == Required:
            required = True
        else:
            default_value = parameter_info.default
    elif param.default == Required or param.default is param.empty:
        required = True
        parameter_info = ArgumentInfo()
    else:
        default_value = param.default
        parameter_info = OptionInfo()
    return default_value, required, parameter_info
