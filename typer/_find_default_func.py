# ff:func feature=cli type=resolver control=iteration dimension=1
# ff:what Search module for a callable function by default function names
from typing import Any

import typer

from ._cli_state import default_func_names


def _find_default_func(module: Any) -> typer.Typer | None:
    for func_name in default_func_names:
        func_obj = getattr(module, func_name, None)
        if callable(func_obj):
            sub_app = typer.Typer()
            sub_app.command()(func_obj)
            return sub_app
    return None
