# ff:func feature=rich type=formatter control=sequence
# ff:what Sanitize help paragraphs by removing single linebreaks for non-markdown mode
from ._collapse_paragraph import _collapse_paragraph
from ._rich_constants import (
    MARKUP_MODE_MARKDOWN,
    MarkupModeStrict,
)


def _sanitize_help_paragraphs(
    *,
    help_value: str,
    markup_mode: MarkupModeStrict,
) -> list[str]:
    paragraphs = help_value.split("\n\n")
    if markup_mode != MARKUP_MODE_MARKDOWN:
        paragraphs = [_collapse_paragraph(x) for x in paragraphs]
    return paragraphs
