# ff:func feature=rich type=formatter control=iteration dimension=1
# ff:what _print_options_panel
import click
from rich.console import Console, RenderableType
from rich.text import Text

from ._build_option_row import _build_option_row
from ._merge_required_column import _merge_required_column
from ._render_options_table import _render_options_table
from ._rich_constants import (
    MarkupModeStrict,
)


def _print_options_panel(
    *,
    name: str,
    params: list[click.Option] | list[click.Argument],
    ctx: click.Context,
    markup_mode: MarkupModeStrict,
    console: Console,
) -> None:
    options_rows: list[list[RenderableType]] = []
    required_rows: list[str | Text] = []
    for param in params:
        row, required = _build_option_row(
            param=param,
            ctx=ctx,
            markup_mode=markup_mode,
        )
        options_rows.append(row)
        required_rows.append(required)
    rows_with_required = _merge_required_column(
        options_rows=options_rows,
        required_rows=required_rows,
    )
    if options_rows:
        _render_options_table(
            name=name,
            rows=rows_with_required,
            console=console,
        )
