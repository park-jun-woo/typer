# ff:func feature=rich type=util control=sequence
# ff:what _has_ansi_character


from ._rich_constants import *  # noqa: F403  # noqa: F403
from ._rich_constants import (
    ANSI_PREFIX,
)


def _has_ansi_character(text: str) -> bool:
    return ANSI_PREFIX in text
