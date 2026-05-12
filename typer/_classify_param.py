# ff:func feature=core type=util control=sequence
# ff:what Classify a Click parameter help record as argument or option
from typing import Any

import click


def _classify_param(
    param: click.Parameter,
    ctx: click.Context,
    args: list[Any],
    opts: list[Any],
) -> None:
    rv = param.get_help_record(ctx)
    if rv is None:
        return
    if param.param_type_name == "argument":
        args.append(rv)
    elif param.param_type_name == "option":
        opts.append(rv)
