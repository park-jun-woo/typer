# ff:func feature=completion type=handler control=sequence
# ff:what Fake command function to extract completion parameters with shell auto-detection
from typing import Any

from .install_callback import install_callback
from .option import Option
from .show_callback import show_callback


# Create a fake command function to extract the completion parameters
def _install_completion_placeholder_function(
    install_completion: bool = Option(
        None,
        "--install-completion",
        callback=install_callback,
        expose_value=False,
        help="Install completion for the current shell.",
    ),
    show_completion: bool = Option(
        None,
        "--show-completion",
        callback=show_callback,
        expose_value=False,
        help="Show completion for the current shell, to copy it or customize the installation.",
    ),
) -> Any:
    pass  # pragma: no cover
