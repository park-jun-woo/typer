# ff:func feature=core type=util control=sequence
# ff:what Resolve help text from callback docstrings in TyperInfo priority chain
import inspect

from ._get_docstring_from_callback import _get_docstring_from_callback
from ._get_docstring_from_instance import _get_docstring_from_instance
from .models import TyperInfo


def _resolve_help_from_docstring(typer_info: TyperInfo) -> str | None:
    if typer_info.callback:
        doc = inspect.getdoc(typer_info.callback)
        if doc:
            return doc
    doc = _get_docstring_from_callback(typer_info)
    if doc:
        return doc
    return _get_docstring_from_instance(typer_info)
