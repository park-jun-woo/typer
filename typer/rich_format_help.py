# ff:func feature=rich type=formatter control=iteration dimension=1
# ff:what rich_format_help
import click
from rich.align import Align
from rich.padding import Padding

from ._collect_help_panels import _collect_help_panels
from ._get_rich_console import _get_rich_console
from ._make_rich_text import _make_rich_text
from ._print_group_commands import _print_group_commands
from ._print_help_text import _print_help_text
from ._print_options_panel import _print_options_panel
from ._rich_constants import *  # noqa: F403  # noqa: F403
from ._rich_constants import (
    ARGUMENTS_PANEL_TITLE,
    OPTIONS_PANEL_TITLE,
    STYLE_USAGE_COMMAND,
    MarkupModeStrict,
)


def rich_format_help(
    *,
    obj: click.Command | click.Group,
    ctx: click.Context,
    markup_mode: MarkupModeStrict,
) -> None:
    """Print nicely formatted help text using rich.

    Based on original code from rich-cli, by @willmcgugan.
    https://github.com/Textualize/rich-cli/blob/8a2767c7a340715fc6fbf4930ace717b9b2fc5e5/src/rich_cli/__main__.py#L162-L236

    Replacement for the click function format_help().
    Takes a command or group and builds the help text output.
    """
    console = _get_rich_console()  # noqa: F405

    console.print(
        Padding(highlighter(obj.get_usage(ctx)), 1),  # noqa: F405
        style=STYLE_USAGE_COMMAND,
    )

    _print_help_text(obj=obj, markup_mode=markup_mode, console=console)

    panel_to_arguments, panel_to_options = _collect_help_panels(obj=obj, ctx=ctx)

    default_arguments = panel_to_arguments.get(ARGUMENTS_PANEL_TITLE, [])
    _print_options_panel(  # noqa: F405
        name=ARGUMENTS_PANEL_TITLE,
        params=default_arguments,
        ctx=ctx,
        markup_mode=markup_mode,
        console=console,
    )
    for panel_name, arguments in panel_to_arguments.items():
        if panel_name == ARGUMENTS_PANEL_TITLE:
            continue
        _print_options_panel(  # noqa: F405
            name=panel_name,
            params=arguments,
            ctx=ctx,
            markup_mode=markup_mode,
            console=console,
        )
    default_options = panel_to_options.get(OPTIONS_PANEL_TITLE, [])
    _print_options_panel(  # noqa: F405
        name=OPTIONS_PANEL_TITLE,
        params=default_options,
        ctx=ctx,
        markup_mode=markup_mode,
        console=console,
    )
    for panel_name, options in panel_to_options.items():
        if panel_name == OPTIONS_PANEL_TITLE:
            continue
        _print_options_panel(  # noqa: F405
            name=panel_name,
            params=options,
            ctx=ctx,
            markup_mode=markup_mode,
            console=console,
        )

    if isinstance(obj, click.Group):
        _print_group_commands(
            obj=obj, ctx=ctx, markup_mode=markup_mode, console=console
        )

    if obj.epilog:
        lines = obj.epilog.split("\n\n")
        epilogue = "\n".join([x.replace("\n", " ").strip() for x in lines])
        epilogue_text = _make_rich_text(  # noqa: F405
            text=epilogue, markup_mode=markup_mode
        )
        console.print(Padding(Align(epilogue_text, pad=False), 1))
