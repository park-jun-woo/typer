# ff:func feature=cli type=handler control=sequence
# ff:what Add a run command to the CLI group from the loaded Typer app
import click

from ._add_run_command import _add_run_command
from .get_typer_from_state import get_typer_from_state
from .state import state


def maybe_add_run_to_cli(cli: click.Group) -> None:
    if "run" in cli.commands:
        return
    if not (state.file or state.module):
        return
    obj = get_typer_from_state()
    if obj:
        _add_run_command(cli=cli, obj=obj)
