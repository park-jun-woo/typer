# ff:func feature=cli type=formatter control=iteration dimension=1
# ff:what Build detailed Markdown docs for each sub-command of a Click Group
import typer
from click import Group


def _build_commands_detail(
    *,
    group: Group,
    ctx: typer.Context,
    commands: list[str],
    indent: int,
    command_name: str,
) -> str:
    from .get_docs_for_click import get_docs_for_click

    docs = ""
    for command in commands:
        command_obj = group.get_command(ctx, command)
        assert command_obj
        use_prefix = command_name if command_name else ""
        docs += get_docs_for_click(
            obj=command_obj, ctx=ctx, indent=indent + 1, call_prefix=use_prefix
        )
    return docs
