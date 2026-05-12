# ff:func feature=cli type=resolver control=iteration dimension=1
# ff:what Search module for a Typer app by default app names
from typing import Any

import typer

from ._cli_state import default_app_names


def _find_default_app(module: Any, local_names_set: set[str]) -> typer.Typer | None:
    for name in default_app_names:
        if name not in local_names_set:
            continue
        obj = getattr(module, name, None)
        if isinstance(obj, typer.Typer):
            return obj
    return None
