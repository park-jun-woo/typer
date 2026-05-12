# ff:func feature=utils type=resolver control=sequence
# ff:what Move default_factory into ParameterInfo default for Click compatibility
from copy import copy

from .default_factory_and_default_value_error import (
    DefaultFactoryAndDefaultValueError,
)
from .models import ParameterInfo


def _resolve_default_factory(
    param_name: str,
    default: ParameterInfo,
) -> ParameterInfo:
    parameter_info = copy(default)
    if parameter_info.default is ... and parameter_info.default_factory:
        parameter_info.default = parameter_info.default_factory
    elif parameter_info.default_factory:
        raise DefaultFactoryAndDefaultValueError(
            argument_name=param_name, param_type=type(parameter_info)
        )
    return parameter_info
