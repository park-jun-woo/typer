# ff:func feature=cli type=formatter control=sequence
# ff:what Build Markdown documentation for sub-commands of a Click Group
import typer
from click import Group

from ._build_commands_detail import _build_commands_detail
from ._build_commands_list import _build_commands_list


def _build_commands_docs(
    *,
    group: Group,
    ctx: typer.Context,
    indent: int,
    command_name: str,
    to_parse: bool,
) -> str:
    commands = group.list_commands(ctx)
    if not commands:
        return ""
    docs = _build_commands_list(
        group=group,
        ctx=ctx,
        commands=commands,
        to_parse=to_parse,
    )
    docs += _build_commands_detail(
        group=group,
        ctx=ctx,
        commands=commands,
        indent=indent,
        command_name=command_name,
    )
    return docs
