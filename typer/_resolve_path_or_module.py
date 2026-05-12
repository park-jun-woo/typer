# ff:func feature=cli type=handler control=sequence
# ff:what Resolve a path-or-module string into state.file or state.module
import re
import sys
from pathlib import Path

import typer

from .state import state


def _resolve_path_or_module(path_or_module: str) -> None:
    file_path = Path(path_or_module)
    if file_path.exists() and file_path.is_file():
        state.file = file_path
        return
    if not re.fullmatch(r"[a-zA-Z_]\w*(\.[a-zA-Z_]\w*)*", path_or_module):
        typer.echo(f"Not a valid file or Python module: {path_or_module}", err=True)
        sys.exit(1)
    state.module = path_or_module
