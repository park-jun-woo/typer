# ff:func feature=core type=util control=sequence
# ff:what get_group
import sys

from .core import (
    TyperGroup,
)
from .get_group_from_info import get_group_from_info
from .models import (
    TyperInfo,
)
from .typer_app import Typer

_original_except_hook = sys.excepthook
_typer_developer_exception_attr_name = "__typer_developer_exception__"


def get_group(typer_instance: Typer) -> TyperGroup:
    group = get_group_from_info(
        TyperInfo(typer_instance),
        pretty_exceptions_short=typer_instance.pretty_exceptions_short,
        rich_markup_mode=typer_instance.rich_markup_mode,
        suggest_commands=typer_instance.suggest_commands,
    )
    return group
