# ff:func feature=core type=util control=sequence
# ff:what Resolve main_type, is_list, is_tuple, parameter_type from annotation
from typing import Any

from ._resolve_origin import _resolve_origin
from ._typing import get_origin
from .get_click_type import get_click_type
from .models import (
    ParameterInfo,
)


def _resolve_main_type(
    *,
    annotation: Any,
    parameter_info: ParameterInfo,
) -> tuple[Any, bool, bool, Any]:
    main_type = annotation
    is_list = False
    is_tuple = False
    parameter_type: Any = None
    origin = get_origin(main_type)
    if origin is not None:
        main_type, is_list, is_tuple, parameter_type = _resolve_origin(
            main_type=main_type,
            origin=origin,
            parameter_info=parameter_info,
        )
    if parameter_type is None:
        parameter_type = get_click_type(
            annotation=main_type, parameter_info=parameter_info
        )
    return main_type, is_list, is_tuple, parameter_type
