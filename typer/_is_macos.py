# ff:func feature=core type=util control=sequence
# ff:what _is_macos
import platform
import sys

_original_except_hook = sys.excepthook
_typer_developer_exception_attr_name = "__typer_developer_exception__"


def _is_macos() -> bool:
    return platform.system() == "Darwin"
