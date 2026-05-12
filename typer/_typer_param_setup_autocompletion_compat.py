# ff:func feature=core type=handler control=sequence
# ff:what Set up legacy autocompletion compatibility for Click parameters
from collections.abc import Callable

import click

from ._compat_autocompletion import _compat_autocompletion


def _typer_param_setup_autocompletion_compat(
    self: click.Parameter,
    *,
    autocompletion: (
        Callable[[click.Context, list[str], str], list[tuple[str, str] | str]] | None
    ) = None,
) -> None:
    if self._custom_shell_complete is not None:
        import warnings

        warnings.warn(
            "In Typer, only the parameter 'autocompletion' is supported. "
            "The support for 'shell_complete' is deprecated and will be removed in upcoming versions. ",
            DeprecationWarning,
            stacklevel=2,
        )

    if autocompletion is not None:
        self._custom_shell_complete = _compat_autocompletion(autocompletion)
