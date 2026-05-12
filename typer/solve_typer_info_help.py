# ff:func feature=core type=util control=sequence
# ff:what solve_typer_info_help
import sys

from ._resolve_explicit_help import _resolve_explicit_help
from ._resolve_help_from_docstring import _resolve_help_from_docstring
from .models import TyperInfo

_original_except_hook = sys.excepthook
_typer_developer_exception_attr_name = "__typer_developer_exception__"


def solve_typer_info_help(typer_info: TyperInfo) -> str:
    explicit = _resolve_explicit_help(typer_info)
    if explicit is not None:
        return explicit
    docstring = _resolve_help_from_docstring(typer_info)
    if docstring is not None:
        return docstring
    return typer_info.help.value
