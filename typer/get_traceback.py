# ff:func feature=rich type=resolver control=sequence
# ff:what get_traceback

from rich.traceback import Traceback
from typer.developer_exception_config import DeveloperExceptionConfig

from ._rich_constants import *  # noqa: F403  # noqa: F403
from ._rich_constants import (
    MAX_WIDTH,
)


def get_traceback(
    exc: BaseException,
    exception_config: DeveloperExceptionConfig,
    internal_dir_names: list[str],
) -> Traceback:
    rich_tb = Traceback.from_exception(
        type(exc),
        exc,
        exc.__traceback__,
        show_locals=exception_config.pretty_exceptions_show_locals,
        suppress=internal_dir_names,
        width=MAX_WIDTH,
        code_width=None,
        word_wrap=True,
    )
    return rich_tb
