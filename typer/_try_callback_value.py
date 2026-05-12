# ff:func feature=core type=util control=sequence
# ff:what Try to get a value from the registered callback of a TyperInfo
from typing import Any

from .models import (
    DefaultPlaceholder,
    TyperInfo,
)


def _try_callback_value(*, name: str, typer_info: TyperInfo) -> Any:
    try:
        callback_value = getattr(
            typer_info.typer_instance.registered_callback,  # type: ignore
            name,
        )
        if not isinstance(callback_value, DefaultPlaceholder):
            return callback_value
    except AttributeError:
        pass
    return None
