# ff:func feature=rich type=formatter control=sequence
# ff:what Merge required markers into option rows as a leading column
from rich.console import RenderableType
from rich.text import Text


def _merge_required_column(
    *,
    options_rows: list[list[RenderableType]],
    required_rows: list[str | Text],
) -> list[list[RenderableType]]:
    if any(required_rows):
        return [
            [required, *row]
            for required, row in zip(required_rows, options_rows, strict=True)
        ]
    return options_rows
