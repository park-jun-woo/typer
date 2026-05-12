# ff:func feature=rich type=util control=sequence
# ff:what rich_render_text


from ._get_rich_console import _get_rich_console
from ._rich_constants import *  # noqa: F403  # noqa: F403


def rich_render_text(text: str) -> str:
    """Remove rich tags and render a pure text representation"""
    console = _get_rich_console()  # noqa: F405
    return "".join(segment.text for segment in console.render(text)).rstrip("\n")
