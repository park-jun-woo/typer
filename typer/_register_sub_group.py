# ff:func feature=core type=util control=iteration dimension=1
# ff:what Register a sub-group's commands into the parent commands dict
import warnings

import click

from .core import TyperGroup


def _register_sub_group(
    *,
    sub_group: TyperGroup,
    commands: dict[str, click.Command],
) -> None:
    if sub_group.name:
        commands[sub_group.name] = sub_group
        return
    if sub_group.callback:
        warnings.warn(
            "The 'callback' parameter is not supported by Typer when using `add_typer` without a name",
            stacklevel=5,
        )
    for sub_command_name, sub_command in sub_group.commands.items():
        commands[sub_command_name] = sub_command
