# ff:func feature=cli type=resolver control=iteration dimension=1
# ff:what Search module for any callable function in non-default attribute names
from typing import Any

import typer

from ._cli_state import default_func_names


def _find_any_func(module: Any, local_names_set: set[str]) -> typer.Typer | None:
    for func_name in local_names_set - set(default_func_names):
        func_obj = getattr(module, func_name)
        if callable(func_obj):
            sub_app = typer.Typer()
            sub_app.command()(func_obj)
            return sub_app
    return None
