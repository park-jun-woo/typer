# ff:func feature=core type=util control=sequence
# ff:what get_install_completion_arguments
import sys

import click

from .completion import get_completion_inspect_parameters
from .get_click_param import get_click_param

_original_except_hook = sys.excepthook
_typer_developer_exception_attr_name = "__typer_developer_exception__"


def get_install_completion_arguments() -> tuple[click.Parameter, click.Parameter]:
    install_param, show_param = get_completion_inspect_parameters()
    click_install_param, _ = get_click_param(install_param)
    click_show_param, _ = get_click_param(show_param)
    return click_install_param, click_show_param
