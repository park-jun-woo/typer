# ff:func feature=cli type=resolver control=sequence
# ff:what Search a Python module for a Typer app or callable function
import sys
from typing import Any

import typer

from ._find_any_app import _find_any_app
from ._find_any_func import _find_any_func
from ._find_default_app import _find_default_app
from ._find_default_func import _find_default_func
from .state import state


def get_typer_from_module(module: Any) -> typer.Typer | None:
    if state.app:
        obj = getattr(module, state.app, None)
        if not isinstance(obj, typer.Typer):
            typer.echo(f"Not a Typer object: --app {state.app}", err=True)
            sys.exit(1)
        return obj
    if state.func:
        func_obj = getattr(module, state.func, None)
        if not callable(func_obj):
            typer.echo(f"Not a function: --func {state.func}", err=True)
            raise typer.Exit(1)
        sub_app = typer.Typer()
        sub_app.command()(func_obj)
        return sub_app
    local_names_set = set(dir(module))
    result = _find_default_app(module, local_names_set)
    if result:
        return result
    result = _find_any_app(module, local_names_set)
    if result:
        return result
    result = _find_default_func(module)
    if result:
        return result
    return _find_any_func(module, local_names_set)
