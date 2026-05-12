# ff:func feature=cli type=formatter control=sequence
# ff:what Generate Markdown documentation for a Click command tree
import typer
from click import Command, Group

from . import core
from ._build_commands_docs import _build_commands_docs
from ._build_params_docs import _build_params_docs
from ._classify_click_params import _classify_click_params
from ._parse_html import _parse_html
from .core import MARKUP_MODE_KEY


def get_docs_for_click(
    *,
    obj: Command,
    ctx: typer.Context,
    indent: int = 0,
    name: str = "",
    call_prefix: str = "",
    title: str | None = None,
) -> str:
    docs = "#" * (1 + indent)
    command_name = name or obj.name
    if call_prefix:
        command_name = f"{call_prefix} {command_name}"
    if not title:
        title = f"`{command_name}`" if command_name else "CLI"
    docs += f" {title}\n\n"
    rich_markup_mode = None
    if hasattr(ctx, "obj") and isinstance(ctx.obj, dict):
        rich_markup_mode = ctx.obj.get(MARKUP_MODE_KEY, None)
    to_parse: bool = bool(core.HAS_RICH and (rich_markup_mode == "rich"))
    if obj.help:
        docs += f"{_parse_html(to_parse, obj.help)}\n\n"
    usage_pieces = obj.collect_usage_pieces(ctx)
    if usage_pieces:
        docs += "**Usage**:\n\n"
        docs += "```console\n"
        docs += "$ "
        if command_name:
            docs += f"{command_name} "
        docs += f"{' '.join(usage_pieces)}\n"
        docs += "```\n\n"
    args, opts = _classify_click_params(obj=obj, ctx=ctx)
    docs += _build_params_docs(args=args, opts=opts, to_parse=to_parse)
    if obj.epilog:
        docs += f"{obj.epilog}\n\n"
    if isinstance(obj, Group):
        docs += _build_commands_docs(
            group=obj,
            ctx=ctx,
            indent=indent,
            command_name=command_name,
            to_parse=to_parse,
        )
    return docs
