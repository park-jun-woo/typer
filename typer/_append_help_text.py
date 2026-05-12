# ff:func feature=rich type=formatter control=sequence
# ff:what Append rendered help text to items list for a parameter
import click
from rich.markdown import Markdown
from rich.text import Text

from ._make_rich_text import _make_rich_text
from ._rich_constants import *  # noqa: F403
from ._rich_constants import (
    STYLE_OPTION_HELP,
    MarkupModeStrict,
)
from ._sanitize_help_paragraphs import _sanitize_help_paragraphs


def _append_help_text(
    *,
    items: list[Text | Markdown],
    param: click.Option | click.Argument | click.Parameter,
    markup_mode: MarkupModeStrict,
) -> None:
    help_value: str | None = getattr(param, "help", None)
    if not help_value:
        return
    paragraphs = _sanitize_help_paragraphs(
        help_value=help_value,
        markup_mode=markup_mode,
    )
    items.append(
        _make_rich_text(  # noqa: F405
            text="\n".join(paragraphs).strip(),
            style=STYLE_OPTION_HELP,
            markup_mode=markup_mode,
        )
    )
