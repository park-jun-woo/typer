# ff:func feature=cli type=command control=sequence
# ff:what CLI entry point that invokes the Typer app
from typing import Any

from ._cli_state import app


def main() -> Any:
    return app()
