# ff:func feature=core type=util control=sequence
# ff:what Get docstring from the typer_instance.info callback of a TyperInfo
import inspect

from .models import (
    DefaultPlaceholder,
    TyperInfo,
)


def _get_docstring_from_instance(typer_info: TyperInfo) -> str | None:
    if not (typer_info.typer_instance and typer_info.typer_instance.info):
        return None
    instance_callback = typer_info.typer_instance.info.callback
    if isinstance(instance_callback, DefaultPlaceholder):
        return None
    return inspect.getdoc(instance_callback) or None
