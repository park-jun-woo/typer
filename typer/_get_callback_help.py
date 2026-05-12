# ff:func feature=core type=util control=sequence
# ff:what Get explicit help from the registered callback of a TyperInfo
import inspect

from .models import (
    DefaultPlaceholder,
    TyperInfo,
)


def _get_callback_help(typer_info: TyperInfo) -> str | None:
    if not (
        typer_info.typer_instance and typer_info.typer_instance.registered_callback
    ):
        return None
    callback_help = typer_info.typer_instance.registered_callback.help
    if isinstance(callback_help, DefaultPlaceholder):
        return None
    return inspect.cleandoc(callback_help or "")
