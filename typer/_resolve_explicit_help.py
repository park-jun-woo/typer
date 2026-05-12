# ff:func feature=core type=util control=sequence
# ff:what Resolve explicit help text from TyperInfo priority chain
import inspect

from ._get_callback_help import _get_callback_help
from ._get_instance_help import _get_instance_help
from .models import (
    DefaultPlaceholder,
    TyperInfo,
)


def _resolve_explicit_help(typer_info: TyperInfo) -> str | None:
    if not isinstance(typer_info.help, DefaultPlaceholder):
        return inspect.cleandoc(typer_info.help or "")
    callback_help = _get_callback_help(typer_info)
    if callback_help is not None:
        return callback_help
    instance_help = _get_instance_help(typer_info)
    if instance_help is not None:
        return instance_help
    return None
