# ff:func feature=cli type=formatter control=iteration dimension=1
# ff:what Classify Click params into argument and option help records
import click
import typer

from ._append_param_record import _append_param_record


def _classify_click_params(
    *,
    obj: click.Command,
    ctx: typer.Context,
) -> tuple[list[tuple[str, str]], list[tuple[str, str]]]:
    args: list[tuple[str, str]] = []
    opts: list[tuple[str, str]] = []
    for param in obj.get_params(ctx):
        _append_param_record(param=param, ctx=ctx, args=args, opts=opts)
    return args, opts
