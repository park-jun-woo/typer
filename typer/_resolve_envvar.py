# ff:func feature=rich type=formatter control=sequence
# ff:what Resolve the environment variable name and string for a Click parameter
import click

from ._envvar_from_autoenv import _envvar_from_autoenv


def _resolve_envvar(
    *,
    param: click.Option | click.Argument | click.Parameter,
    ctx: click.Context,
) -> tuple[str | list[str] | None, str]:
    envvar = getattr(param, "envvar", None)
    var_str = ""
    if envvar is None:
        envvar = _envvar_from_autoenv(param=param, ctx=ctx)
    if envvar is not None:
        var_str = (
            envvar if isinstance(envvar, str) else ", ".join(str(d) for d in envvar)
        )
    return envvar, var_str
