# ff:func feature=core type=util control=sequence
# ff:what Resolve a single TyperInfo field value through the priority chain
from typing import Any

from ._try_callback_value import _try_callback_value
from ._try_instance_value import _try_instance_value
from .models import (
    DefaultPlaceholder,
    TyperInfo,
)


def _resolve_typer_info_value(
    *,
    name: str,
    value: Any,
    typer_info: TyperInfo,
) -> Any:
    if not isinstance(value, DefaultPlaceholder):
        return value
    callback_value = _try_callback_value(name=name, typer_info=typer_info)
    if callback_value is not None:
        return callback_value
    instance_value = _try_instance_value(name=name, typer_info=typer_info)
    if instance_value is not None:
        return instance_value
    return value.value
