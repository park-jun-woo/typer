# ff:func feature=rich type=formatter control=iteration dimension=1
# ff:what Render and print an options table panel from collected rows
from typing import Any

from rich import box
from rich.console import Console, RenderableType
from rich.panel import Panel
from rich.table import Table

from ._rich_constants import (
    ALIGN_OPTIONS_PANEL,
    STYLE_OPTIONS_PANEL_BORDER,
    STYLE_OPTIONS_TABLE_BORDER_STYLE,
    STYLE_OPTIONS_TABLE_BOX,
    STYLE_OPTIONS_TABLE_LEADING,
    STYLE_OPTIONS_TABLE_PAD_EDGE,
    STYLE_OPTIONS_TABLE_PADDING,
    STYLE_OPTIONS_TABLE_ROW_STYLES,
    STYLE_OPTIONS_TABLE_SHOW_LINES,
)


def _render_options_table(
    *,
    name: str,
    rows: list[list[RenderableType]],
    console: Console,
) -> None:
    t_styles: dict[str, Any] = {
        "show_lines": STYLE_OPTIONS_TABLE_SHOW_LINES,
        "leading": STYLE_OPTIONS_TABLE_LEADING,
        "box": STYLE_OPTIONS_TABLE_BOX,
        "border_style": STYLE_OPTIONS_TABLE_BORDER_STYLE,
        "row_styles": STYLE_OPTIONS_TABLE_ROW_STYLES,
        "pad_edge": STYLE_OPTIONS_TABLE_PAD_EDGE,
        "padding": STYLE_OPTIONS_TABLE_PADDING,
    }
    box_style = getattr(box, t_styles.pop("box"), None)
    options_table = Table(
        highlight=True,
        show_header=False,
        expand=True,
        box=box_style,
        **t_styles,
    )
    for row in rows:
        options_table.add_row(*row)
    console.print(
        Panel(
            options_table,
            border_style=STYLE_OPTIONS_PANEL_BORDER,
            title=name,
            title_align=ALIGN_OPTIONS_PANEL,
        )
    )
