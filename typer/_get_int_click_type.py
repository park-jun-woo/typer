# ff:func feature=core type=util control=sequence
# ff:what Return the appropriate Click int type, with optional range constraints
import click

from .models import ParameterInfo


def _get_int_click_type(parameter_info: ParameterInfo) -> click.ParamType:
    if parameter_info.min is not None or parameter_info.max is not None:
        min_ = None
        max_ = None
        if parameter_info.min is not None:
            min_ = int(parameter_info.min)
        if parameter_info.max is not None:
            max_ = int(parameter_info.max)
        return click.IntRange(min=min_, max=max_, clamp=parameter_info.clamp)
    return click.INT
