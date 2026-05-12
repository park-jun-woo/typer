# ff:func feature=core type=handler control=sequence
# ff:what Build a Click-compatible shell_complete function from legacy autocompletion callback
from collections.abc import Callable

import click
import click.core


def _compat_autocompletion(
    autocompletion: Callable[
        [click.Context, list[str], str], list[tuple[str, str] | str]
    ],
) -> Callable[
    [click.Context, click.core.Parameter, str],
    list["click.shell_completion.CompletionItem"],
]:
    def compat_autocompletion(
        ctx: click.Context, param: click.core.Parameter, incomplete: str
    ) -> list["click.shell_completion.CompletionItem"]:
        from click.shell_completion import CompletionItem

        out = []

        for c in autocompletion(ctx, [], incomplete):
            if isinstance(c, tuple):
                use_completion = CompletionItem(c[0], help=c[1])
            else:
                assert isinstance(c, str)
                use_completion = CompletionItem(c)

            if use_completion.value.startswith(incomplete):
                out.append(use_completion)

        return out

    return compat_autocompletion
