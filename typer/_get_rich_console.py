# ff:func feature=rich type=formatter control=sequence
# ff:what _get_rich_console

from rich.console import Console
from rich.theme import Theme

from ._rich_constants import *  # noqa: F403  # noqa: F403
from ._rich_constants import (
    COLOR_SYSTEM,
    FORCE_TERMINAL,
    MAX_WIDTH,
    STYLE_METAVAR,
    STYLE_METAVAR_SEPARATOR,
    STYLE_NEGATIVE_OPTION,
    STYLE_NEGATIVE_SWITCH,
    STYLE_OPTION,
    STYLE_SWITCH,
    STYLE_USAGE,
)


def _get_rich_console(stderr: bool = False) -> Console:
    return Console(
        theme=Theme(
            {
                "option": STYLE_OPTION,
                "switch": STYLE_SWITCH,
                "negative_option": STYLE_NEGATIVE_OPTION,
                "negative_switch": STYLE_NEGATIVE_SWITCH,
                "metavar": STYLE_METAVAR,
                "metavar_sep": STYLE_METAVAR_SEPARATOR,
                "usage": STYLE_USAGE,
            },
        ),
        highlighter=highlighter,  # noqa: F405
        color_system=COLOR_SYSTEM,
        force_terminal=FORCE_TERMINAL,
        width=MAX_WIDTH,
        stderr=stderr,
    )
