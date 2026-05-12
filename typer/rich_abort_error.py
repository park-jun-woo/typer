# ff:func feature=rich type=util control=sequence
# ff:what rich_abort_error


from ._get_rich_console import _get_rich_console
from ._rich_constants import *  # noqa: F403  # noqa: F403
from ._rich_constants import (
    ABORTED_TEXT,
    STYLE_ABORTED,
)


def rich_abort_error() -> None:
    """Print richly formatted abort error."""
    console = _get_rich_console(stderr=True)  # noqa: F405
    console.print(ABORTED_TEXT, style=STYLE_ABORTED)
