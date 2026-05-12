# ff:func feature=rich type=formatter control=sequence
# ff:what Print the help text section of rich formatted help
import click
from rich.align import Align
from rich.console import Console
from rich.padding import Padding

from ._get_help_text import _get_help_text
from ._rich_constants import *  # noqa: F403
from ._rich_constants import MarkupModeStrict


def _print_help_text(
    *,
    obj: click.Command | click.Group,
    markup_mode: MarkupModeStrict,
    console: Console,
) -> None:
    if not obj.help:
        return
    console.print(
        Padding(
            Align(
                _get_help_text(  # noqa: F405
                    obj=obj,
                    markup_mode=markup_mode,
                ),
                pad=False,
            ),
            (0, 1, 1, 1),
        )
    )
