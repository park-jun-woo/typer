# ff:func feature=core type=util control=sequence
# ff:what Format the extra metadata string for option help, with optional rich escaping
import click

MARKUP_MODE_KEY = "TYPER_RICH_MARKUP_MODE"


def _format_extra_str(
    *,
    extra: list[str],
    ctx: click.Context,
) -> str:
    extra_str = "; ".join(extra)
    extra_str = f"[{extra_str}]"
    rich_markup_mode = None
    if hasattr(ctx, "obj") and isinstance(ctx.obj, dict):
        rich_markup_mode = ctx.obj.get(MARKUP_MODE_KEY, None)
    from . import core

    if core.HAS_RICH and rich_markup_mode == "rich":
        from . import rich_utils

        extra_str = rich_utils.escape_before_html_export(extra_str)
    return extra_str
