# ff:func feature=rich type=formatter control=sequence
# ff:what Build a table row and deprecated marker for a single command
import click
from rich.console import RenderableType
from rich.text import Text

from ._make_command_help import _make_command_help
from ._rich_constants import *  # noqa: F403
from ._rich_constants import (
    DEPRECATED_STRING,
    STYLE_DEPRECATED,
    STYLE_DEPRECATED_COMMAND,
    MarkupModeStrict,
)


def _build_command_row(
    *,
    command: click.Command,
    markup_mode: MarkupModeStrict,
) -> tuple[list[RenderableType | None], RenderableType | None]:
    helptext = command.short_help or command.help or ""
    command_name = command.name or ""
    if command.deprecated:
        command_name_text = Text(f"{command_name}", style=STYLE_DEPRECATED_COMMAND)
        deprecated_text: RenderableType | None = Text(
            DEPRECATED_STRING, style=STYLE_DEPRECATED
        )
    else:
        command_name_text = Text(command_name)
        deprecated_text = None
    row: list[RenderableType | None] = [
        command_name_text,
        _make_command_help(  # noqa: F405
            help_text=helptext,
            markup_mode=markup_mode,
        ),
    ]
    return row, deprecated_text
