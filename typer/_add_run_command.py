# ff:func feature=cli type=handler control=sequence
# ff:what Add a run command to a click Group from a Typer app
import click
import typer.main


def _add_run_command(*, cli: click.Group, obj: typer.main.Typer) -> None:
    obj._add_completion = False
    click_obj = typer.main.get_command(obj)
    click_obj.name = "run"
    if not click_obj.help:
        click_obj.help = "Run the provided Typer app."
    cli.add_command(click_obj)
