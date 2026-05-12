# ff:func feature=core type=util control=sequence
# ff:what Resolve envvar string for a TyperOption help record
from gettext import gettext as _

import click


def _resolve_option_envvar(
    *,
    option: click.core.Option,
    ctx: click.Context,
) -> str | None:
    if not option.show_envvar:
        return None
    envvar = option.envvar
    if envvar is None:
        if (
            option.allow_from_autoenv
            and ctx.auto_envvar_prefix is not None
            and option.name is not None
        ):
            envvar = f"{ctx.auto_envvar_prefix}_{option.name.upper()}"
    if envvar is None:
        return None
    var_str = envvar if isinstance(envvar, str) else ", ".join(str(d) for d in envvar)
    return _("env var: {var}").format(var=var_str)
