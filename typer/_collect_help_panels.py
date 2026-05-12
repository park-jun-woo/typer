# ff:func feature=rich type=formatter control=iteration dimension=1
# ff:what Collect params into argument and option panels by help panel name
from collections import defaultdict

import click

from ._classify_param_to_panel import _classify_param_to_panel


def _collect_help_panels(
    *,
    obj: click.Command | click.Group,
    ctx: click.Context,
) -> tuple[
    defaultdict[str, list[click.Argument]],
    defaultdict[str, list[click.Option]],
]:
    panel_to_arguments: defaultdict[str, list[click.Argument]] = defaultdict(list)
    panel_to_options: defaultdict[str, list[click.Option]] = defaultdict(list)
    for param in obj.get_params(ctx):
        if getattr(param, "hidden", False):
            continue
        _classify_param_to_panel(
            param=param,
            panel_to_arguments=panel_to_arguments,
            panel_to_options=panel_to_options,
        )
    return panel_to_arguments, panel_to_options
