# ff:func feature=rich type=formatter control=sequence
# ff:what _get_parameter_help

import click
from rich.columns import Columns
from rich.markdown import Markdown
from rich.text import Text

from ._append_default_text import _append_default_text
from ._append_help_text import _append_help_text
from ._resolve_envvar import _resolve_envvar
from ._rich_constants import (
    ENVVAR_STRING,
    REQUIRED_LONG_STRING,
    STYLE_OPTION_ENVVAR,
    STYLE_REQUIRED_LONG,
    MarkupModeStrict,
)


def _get_parameter_help(
    *,
    param: click.Option | click.Argument | click.Parameter,
    ctx: click.Context,
    markup_mode: MarkupModeStrict,
) -> Columns:
    """Build primary help text for a click option or argument.

    Returns the prose help text for an option or argument, rendered either
    as a Rich Text object or as Markdown.
    Additional elements are appended to show the default and required status if
    applicable.
    """
    # import here to avoid cyclic imports
    from .core import TyperArgument, TyperOption

    items: list[Text | Markdown] = []

    # Get the environment variable first

    envvar, var_str = _resolve_envvar(param=param, ctx=ctx)

    # Main help text
    _append_help_text(items=items, param=param, markup_mode=markup_mode)

    # Environment variable AFTER help text
    if envvar and getattr(param, "show_envvar", None):
        items.append(Text(ENVVAR_STRING.format(var_str), style=STYLE_OPTION_ENVVAR))

    # Default value
    # This uses Typer's specific param._get_default_string
    _append_default_text(
        items=items,
        param=param,
        ctx=ctx,
        typer_option_cls=TyperOption,
        typer_argument_cls=TyperArgument,
    )

    # Required?
    if param.required:
        items.append(Text(REQUIRED_LONG_STRING, style=STYLE_REQUIRED_LONG))

    # Use Columns - this allows us to group different renderable types
    # (Text, Markdown) onto a single line.
    return Columns(items)
