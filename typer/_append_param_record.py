# ff:func feature=cli type=formatter control=sequence
# ff:what Append a param's help record to the appropriate args or opts list
import click
import typer


def _append_param_record(
    *,
    param: click.Parameter,
    ctx: typer.Context,
    args: list[tuple[str, str]],
    opts: list[tuple[str, str]],
) -> None:
    rv = param.get_help_record(ctx)
    if rv is None:
        return
    if param.param_type_name == "argument":
        args.append(rv)
    elif param.param_type_name == "option":
        opts.append(rv)
