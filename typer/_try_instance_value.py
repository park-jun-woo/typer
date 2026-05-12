# ff:func feature=core type=util control=sequence
# ff:what Try to get a value from the typer_instance.info of a TyperInfo
from typing import Any

from .models import (
    DefaultPlaceholder,
    TyperInfo,
)


def _try_instance_value(*, name: str, typer_info: TyperInfo) -> Any:
    try:
        instance_value = getattr(
            typer_info.typer_instance.info,  # type: ignore
            name,
        )
        if not isinstance(instance_value, DefaultPlaceholder):
            return instance_value
    except AttributeError:
        pass
    return None
