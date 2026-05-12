# ff:func feature=utils type=parser control=iteration dimension=1
# ff:what Extract typed parameter metadata from a function signature
import inspect
from collections.abc import Callable
from typing import Any

from ._process_param_annotation import _process_param_annotation
from ._typing import get_type_hints
from .models import ParamMeta


def get_params_from_function(func: Callable[..., Any]) -> dict[str, ParamMeta]:
    signature = inspect.signature(func, eval_str=True)
    type_hints = get_type_hints(func)
    params = {}
    for param in signature.parameters.values():
        params[param.name] = _process_param_annotation(param, type_hints)
    return params
