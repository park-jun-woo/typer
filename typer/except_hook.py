# ff:func feature=core type=util control=iteration dimension=1
# ff:what except_hook
import os
import sys
import traceback
from traceback import StackSummary
from types import TracebackType

import click

from ._filter_traceback_stack import _filter_traceback_stack
from .models import (
    DeveloperExceptionConfig,
)

_original_except_hook = __import__("sys").excepthook
_typer_developer_exception_attr_name = "__typer_developer_exception__"

_original_except_hook = sys.excepthook
_typer_developer_exception_attr_name = "__typer_developer_exception__"


def except_hook(
    exc_type: type[BaseException], exc_value: BaseException, tb: TracebackType | None
) -> None:
    exception_config: DeveloperExceptionConfig | None = getattr(
        exc_value, _typer_developer_exception_attr_name, None
    )
    standard_traceback = os.getenv(
        "TYPER_STANDARD_TRACEBACK", os.getenv("_TYPER_STANDARD_TRACEBACK")
    )
    if (
        standard_traceback
        or not exception_config
        or not exception_config.pretty_exceptions_enable
    ):
        _original_except_hook(exc_type, exc_value, tb)
        return
    typer_path = os.path.dirname(__file__)
    click_path = os.path.dirname(click.__file__)
    internal_dir_names = [typer_path, click_path]
    exc = exc_value
    from . import main as _main_mod

    if _main_mod.HAS_RICH:
        from . import rich_utils

        rich_tb = rich_utils.get_traceback(exc, exception_config, internal_dir_names)
        console_stderr = rich_utils._get_rich_console(stderr=True)
        console_stderr.print(rich_tb)
        return
    tb_exc = traceback.TracebackException.from_exception(exc)
    stack = _filter_traceback_stack(
        tb_stack=tb_exc.stack,
        internal_dir_names=internal_dir_names,
        pretty_exceptions_short=exception_config.pretty_exceptions_short,
    )
    # Type ignore ref: https://github.com/python/typeshed/pull/8244
    final_stack_summary = StackSummary.from_list(stack)
    tb_exc.stack = final_stack_summary
    for line in tb_exc.format():
        print(line, file=sys.stderr)
    return
