# ff:func feature=rich type=formatter control=sequence
# ff:what Classify a single param into the argument or option panel dict
from collections import defaultdict

import click

from ._rich_constants import (
    _RICH_HELP_PANEL_NAME,
    ARGUMENTS_PANEL_TITLE,
    OPTIONS_PANEL_TITLE,
)


def _classify_param_to_panel(
    *,
    param: click.Parameter,
    panel_to_arguments: defaultdict[str, list[click.Argument]],
    panel_to_options: defaultdict[str, list[click.Option]],
) -> None:
    if isinstance(param, click.Argument):
        panel_name = (
            getattr(param, _RICH_HELP_PANEL_NAME, None) or ARGUMENTS_PANEL_TITLE
        )
        panel_to_arguments[panel_name].append(param)
    elif isinstance(param, click.Option):
        panel_name = getattr(param, _RICH_HELP_PANEL_NAME, None) or OPTIONS_PANEL_TITLE
        panel_to_options[panel_name].append(param)
