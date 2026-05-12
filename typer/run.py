# ff:func feature=core type=util control=sequence
# ff:what run
import sys
from collections.abc import Callable
from typing import Annotated, Any

from annotated_doc import Doc

from .typer_app import Typer

_original_except_hook = sys.excepthook
_typer_developer_exception_attr_name = "__typer_developer_exception__"


def run(
    function: Annotated[
        Callable[..., Any],
        Doc("""
            The function that should power this CLI application.
            """),
    ],
) -> None:
    """
    This function converts a given function to a CLI application with `Typer()` and executes it.

    ## Example

    ```python
    import typer

    def main(name: str):
        print(f"Hello {name}")

    if __name__ == "__main__":
        typer.run(main)
    ```
    """
    app = Typer(add_completion=False)
    app.command()(function)
    app()
