# ff:func feature=core type=util control=sequence
# ff:what Return the appropriate Click float type, with optional range constraints
import click

from .models import ParameterInfo


def _get_float_click_type(parameter_info: ParameterInfo) -> click.ParamType:
    if parameter_info.min is not None or parameter_info.max is not None:
        return click.FloatRange(
            min=parameter_info.min,
            max=parameter_info.max,
            clamp=parameter_info.clamp,
        )
    return click.FLOAT
