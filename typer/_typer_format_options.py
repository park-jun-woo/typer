# ff:func feature=core type=formatter control=iteration dimension=1
# ff:what Format CLI arguments and options into separate help sections
from gettext import gettext as _

import click
import click.core

from ._classify_param import _classify_param


def _typer_format_options(
    self: click.core.Command, *, ctx: click.Context, formatter: click.HelpFormatter
) -> None:
    args: list[tuple[str, str]] = []
    opts: list[tuple[str, str]] = []
    for param in self.get_params(ctx):
        _classify_param(param, ctx, args, opts)

    if args:
        with formatter.section(_("Arguments")):
            formatter.write_dl(args)
    if opts:
        with formatter.section(_("Options")):
            formatter.write_dl(opts)
