# ff:func feature=core type=util control=sequence
# ff:what Get explicit help from the typer_instance.info of a TyperInfo
import inspect

from .models import (
    DefaultPlaceholder,
    TyperInfo,
)


def _get_instance_help(typer_info: TyperInfo) -> str | None:
    if not (typer_info.typer_instance and typer_info.typer_instance.info):
        return None
    instance_help = typer_info.typer_instance.info.help
    if isinstance(instance_help, DefaultPlaceholder):
        return None
    return inspect.cleandoc(instance_help or "")
