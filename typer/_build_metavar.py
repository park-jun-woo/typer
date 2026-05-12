# ff:func feature=rich type=formatter control=sequence
# ff:what Build a metavar Text widget for a click option or argument
import click
from rich.text import Text

from ._rich_constants import (
    RANGE_STRING,
    STYLE_METAVAR,
)


def _build_metavar(
    *,
    param: click.Option | click.Argument,
    ctx: click.Context,
) -> Text:
    metavar = Text(style=STYLE_METAVAR, overflow="fold")
    metavar_str = param.make_metavar(ctx=ctx)
    if (
        isinstance(param, click.Argument)
        and param.name
        and metavar_str == param.name.upper()
    ):
        metavar_str = param.type.name.upper()
    if metavar_str != "BOOLEAN":
        metavar.append(metavar_str)
    if (
        isinstance(param.type, click.types._NumberRangeBase)
        and isinstance(param, click.Option)
        and not (param.count and param.type.min == 0 and param.type.max is None)
    ):
        range_str = param.type._describe_range()
        if range_str:
            metavar.append(RANGE_STRING.format(range_str))
    return metavar
