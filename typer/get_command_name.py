# ff:func feature=core type=util control=sequence
# ff:what get_command_name
import sys

_original_except_hook = sys.excepthook
_typer_developer_exception_attr_name = "__typer_developer_exception__"


def get_command_name(name: str) -> str:
    return name.lower().replace("_", "-")
