# ff:func feature=cli type=handler control=sequence
# ff:what Print Typer version and exit when --version flag is used
import click
import typer

from . import __version__


def print_version(ctx: click.Context, param: click.Option, value: bool) -> None:
    if not value or ctx.resilient_parsing:
        return
    typer.echo(f"Typer version: {__version__}")
    raise typer.Exit()
