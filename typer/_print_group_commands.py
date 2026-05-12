# ff:func feature=rich type=formatter control=iteration dimension=1
# ff:what Print command panels for a Click Group's commands
from collections import defaultdict

import click
from rich.console import Console

from ._print_commands_panel import _print_commands_panel
from ._rich_constants import *  # noqa: F403
from ._rich_constants import (
    _RICH_HELP_PANEL_NAME,
    COMMANDS_PANEL_TITLE,
    MarkupModeStrict,
)


def _print_group_commands(
    *,
    obj: click.Group,
    ctx: click.Context,
    markup_mode: MarkupModeStrict,
    console: Console,
) -> None:
    panel_to_commands: defaultdict[str, list[click.Command]] = defaultdict(list)
    for command_name in obj.list_commands(ctx):
        command = obj.get_command(ctx, command_name)
        if command and not command.hidden:
            panel_name = (
                getattr(command, _RICH_HELP_PANEL_NAME, None) or COMMANDS_PANEL_TITLE
            )
            panel_to_commands[panel_name].append(command)
    max_cmd_len = max(
        [
            len(command.name or "")
            for commands in panel_to_commands.values()
            for command in commands
        ],
        default=0,
    )
    default_commands = panel_to_commands.get(COMMANDS_PANEL_TITLE, [])
    _print_commands_panel(  # noqa: F405
        name=COMMANDS_PANEL_TITLE,
        commands=default_commands,
        markup_mode=markup_mode,
        console=console,
        cmd_len=max_cmd_len,
    )
    for panel_name, commands in panel_to_commands.items():
        if panel_name == COMMANDS_PANEL_TITLE:
            continue
        _print_commands_panel(  # noqa: F405
            name=panel_name,
            commands=commands,
            markup_mode=markup_mode,
            console=console,
            cmd_len=max_cmd_len,
        )
