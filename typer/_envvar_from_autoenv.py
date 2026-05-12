# ff:func feature=rich type=formatter control=sequence
# ff:what Derive envvar name from autoenv prefix when allow_from_autoenv is set
import click


def _envvar_from_autoenv(
    *,
    param: click.Option | click.Argument | click.Parameter,
    ctx: click.Context,
) -> str | None:
    if (
        getattr(param, "allow_from_autoenv", None)
        and getattr(ctx, "auto_envvar_prefix", None) is not None
        and param.name is not None
    ):
        return f"{ctx.auto_envvar_prefix}_{param.name.upper()}"
    return None
