# ff:func feature=cli type=formatter control=iteration dimension=1
# ff:what Build Markdown list of sub-commands for a Click Group
import typer
from click import Group

from ._parse_html import _parse_html


def _build_commands_list(
    *,
    group: Group,
    ctx: typer.Context,
    commands: list[str],
    to_parse: bool,
) -> str:
    docs = "**Commands**:\n\n"
    for command in commands:
        command_obj = group.get_command(ctx, command)
        assert command_obj
        docs += f"* `{command_obj.name}`"
        command_help = command_obj.get_short_help_str()
        if command_help:
            docs += f": {_parse_html(to_parse, command_help)}"
        docs += "\n"
    docs += "\n"
    return docs
