# ff:func feature=cli type=resolver control=iteration dimension=1
# ff:what Search module for any Typer app in non-default attribute names
from typing import Any

import typer

from ._cli_state import default_app_names


def _find_any_app(module: Any, local_names_set: set[str]) -> typer.Typer | None:
    for name in local_names_set - set(default_app_names):
        obj = getattr(module, name)
        if isinstance(obj, typer.Typer):
            return obj
    return None
