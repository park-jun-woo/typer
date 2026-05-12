# ff:func feature=core type=util control=sequence
# ff:what _is_linux_or_bsd
import platform
import sys

_original_except_hook = sys.excepthook
_typer_developer_exception_attr_name = "__typer_developer_exception__"


def _is_linux_or_bsd() -> bool:
    if platform.system() == "Linux":
        return True

    return "BSD" in platform.system()
