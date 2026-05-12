# ff:func feature=rich type=formatter control=sequence
# ff:what Append default-value text to items list for a Typer parameter
from typing import Any

import click
from rich.markdown import Markdown
from rich.text import Text

from ._rich_constants import (
    DEFAULT_STRING,
    STYLE_OPTION_DEFAULT,
)


def _append_default_text(
    *,
    items: list[Text | Markdown],
    param: click.Option | click.Argument | click.Parameter,
    ctx: click.Context,
    typer_option_cls: type,
    typer_argument_cls: type,
) -> None:
    if not isinstance(param, (typer_option_cls, typer_argument_cls)):
        return
    default_value: Any = param._extract_default_help_str(ctx=ctx)
    show_default_is_str = isinstance(param.show_default, str)
    if not (
        show_default_is_str
        or (default_value is not None and (param.show_default or ctx.show_default))
    ):
        return
    default_str = param._get_default_string(
        ctx=ctx,
        show_default_is_str=show_default_is_str,
        default_value=default_value,
    )
    if default_str:
        items.append(
            Text(
                DEFAULT_STRING.format(default_str),
                style=STYLE_OPTION_DEFAULT,
            )
        )
