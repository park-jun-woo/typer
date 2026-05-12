# ff:func feature=completion type=resolver control=sequence
# ff:what Extract install and show completion parameters from placeholder functions
import os

from .completion_init import completion_init
from .get_params_from_function import get_params_from_function
from .param_meta import ParamMeta


def get_completion_inspect_parameters() -> tuple[ParamMeta, ParamMeta]:
    completion_init()
    test_disable_detection = os.getenv("_TYPER_COMPLETE_TEST_DISABLE_SHELL_DETECTION")
    if not test_disable_detection:
        from ._install_completion_placeholder_function import (
            _install_completion_placeholder_function,
        )

        parameters = get_params_from_function(_install_completion_placeholder_function)
    else:
        from ._install_completion_no_auto_placeholder_function import (
            _install_completion_no_auto_placeholder_function,
        )

        parameters = get_params_from_function(
            _install_completion_no_auto_placeholder_function
        )
    install_param, show_param = parameters.values()
    return install_param, show_param
