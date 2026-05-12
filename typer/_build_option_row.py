# ff:func feature=rich type=formatter control=iteration dimension=1
# ff:what Build a table row and required marker for a single option/argument parameter
import click
from rich.console import RenderableType
from rich.text import Text

from ._build_metavar import _build_metavar
from ._get_parameter_help import _get_parameter_help
from ._rich_constants import *  # noqa: F403
from ._rich_constants import (
    REQUIRED_SHORT_STRING,
    STYLE_REQUIRED_SHORT,
    MarkupModeStrict,
)


def _build_option_row(
    *,
    param: click.Option | click.Argument,
    ctx: click.Context,
    markup_mode: MarkupModeStrict,
) -> tuple[list[RenderableType], str | Text]:
    opt_long_strs = []
    opt_short_strs = []
    secondary_opt_long_strs = []
    secondary_opt_short_strs = []
    for opt_str in param.opts:
        if "--" in opt_str:
            opt_long_strs.append(opt_str)
        else:
            opt_short_strs.append(opt_str)
    for opt_str in param.secondary_opts:
        if "--" in opt_str:
            secondary_opt_long_strs.append(opt_str)
        else:
            secondary_opt_short_strs.append(opt_str)

    metavar = _build_metavar(param=param, ctx=ctx)

    required: str | Text = ""
    if param.required:
        required = Text(REQUIRED_SHORT_STRING, style=STYLE_REQUIRED_SHORT)

    row: list[RenderableType] = [
        highlighter(",".join(opt_long_strs)),  # noqa: F405
        highlighter(",".join(opt_short_strs)),  # noqa: F405
        negative_highlighter(",".join(secondary_opt_long_strs)),  # noqa: F405
        negative_highlighter(",".join(secondary_opt_short_strs)),  # noqa: F405
        metavar_highlighter(metavar),  # noqa: F405
        _get_parameter_help(  # noqa: F405
            param=param,
            ctx=ctx,
            markup_mode=markup_mode,
        ),
    ]
    return row, required
