# ff:func feature=core type=formatter control=sequence
# ff:what Format a parameter default value as a display string for help text
import inspect
from collections.abc import Callable
from enum import Enum
from gettext import gettext as _
from typing import TYPE_CHECKING, Any

import click

from ._get_bool_flag_default_string import _get_bool_flag_default_string

if TYPE_CHECKING:
    from .typer_argument import TyperArgument
    from .typer_option import TyperOption


def _get_default_string(
    obj: "TyperArgument | TyperOption",
    *,
    ctx: click.Context,
    show_default_is_str: bool,
    default_value: list[Any] | tuple[Any, ...] | str | Callable[..., Any] | Any,
) -> str:
    from .typer_option import TyperOption

    # Extracted from click.core.Option.get_help_record() to be reused by
    # rich_utils avoiding RegEx hacks
    if show_default_is_str:
        default_string = f"({obj.show_default})"
    elif isinstance(default_value, (list, tuple)):
        default_string = ", ".join(
            _get_default_string(
                obj, ctx=ctx, show_default_is_str=show_default_is_str, default_value=d
            )
            for d in default_value
        )
    elif isinstance(default_value, Enum):
        default_string = str(default_value.value)
    elif inspect.isfunction(default_value):
        default_string = _("(dynamic)")
    elif isinstance(obj, TyperOption) and obj.is_bool_flag and obj.secondary_opts:
        default_string = _get_bool_flag_default_string(obj, default_value)
    elif (
        isinstance(obj, TyperOption)
        and obj.is_bool_flag
        and not obj.secondary_opts
        and not default_value
    ):
        default_string = ""
    else:
        default_string = str(default_value)
    return default_string
