# ff:func feature=core type=util control=sequence
# ff:what Get docstring from the registered callback of a TyperInfo
import inspect

from .models import (
    DefaultPlaceholder,
    TyperInfo,
)


def _get_docstring_from_callback(typer_info: TyperInfo) -> str | None:
    if not (
        typer_info.typer_instance and typer_info.typer_instance.registered_callback
    ):
        return None
    callback = typer_info.typer_instance.registered_callback.callback
    if isinstance(callback, DefaultPlaceholder):
        return None
    return inspect.getdoc(callback or "") or None
