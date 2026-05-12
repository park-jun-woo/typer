# ff:type feature=cli type=command
# ff:what Click Group subclass that lazily adds run command from state
from typing import Any

import click
import typer.core
from click import Command

from .maybe_add_run_to_cli import maybe_add_run_to_cli
from .maybe_update_state import maybe_update_state


class TyperCLIGroup(typer.core.TyperGroup):
    def list_commands(self, ctx: click.Context) -> list[str]:
        self.maybe_add_run(ctx)
        return super().list_commands(ctx)

    def get_command(
        self, ctx: click.Context, name: str
    ) -> Command | None:  # ty: ignore[invalid-method-override]
        self.maybe_add_run(ctx)
        return super().get_command(ctx, name)

    def invoke(self, ctx: click.Context) -> Any:
        self.maybe_add_run(ctx)
        return super().invoke(ctx)

    def maybe_add_run(self, ctx: click.Context) -> None:
        maybe_update_state(ctx)
        maybe_add_run_to_cli(self)
