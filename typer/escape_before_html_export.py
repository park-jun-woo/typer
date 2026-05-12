# ff:func feature=rich type=util control=sequence
# ff:what escape_before_html_export

from rich.markup import escape

from ._rich_constants import *  # noqa: F403  # noqa: F403


def escape_before_html_export(input_text: str) -> str:
    """Ensure that the input string can be used for HTML export."""
    return escape(input_text).strip()
