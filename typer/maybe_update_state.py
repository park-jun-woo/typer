# ff:func feature=cli type=handler control=sequence
# ff:what Update CLI state from Click context parameters
import click

from ._resolve_path_or_module import _resolve_path_or_module
from .state import state


def maybe_update_state(ctx: click.Context) -> None:
    path_or_module = ctx.params.get("path_or_module")
    if path_or_module:
        _resolve_path_or_module(path_or_module)
    app_name = ctx.params.get("app")
    if app_name:
        state.app = app_name
    func_name = ctx.params.get("func")
    if func_name:
        state.func = func_name
