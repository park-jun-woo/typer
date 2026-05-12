# ff:func feature=core type=util control=sequence
# ff:what Resolve union/list/tuple from type origin and return resolved type info
from typing import Any

from ._typing import get_args, get_origin, is_union
from .get_click_type import get_click_type
from .lenient_issubclass import lenient_issubclass
from .models import (
    NoneType,
    ParameterInfo,
)


def _resolve_origin(
    *,
    main_type: Any,
    origin: Any,
    parameter_info: ParameterInfo,
) -> tuple[Any, bool, bool, Any]:
    is_list = False
    is_tuple = False
    parameter_type: Any = None
    if is_union(origin):
        types = [t for t in get_args(main_type) if t is not NoneType]
        assert len(types) == 1, "Typer Currently doesn't support Union types"
        main_type = types[0]
        origin = get_origin(main_type)
    if lenient_issubclass(origin, list):
        main_type = get_args(main_type)[0]
        assert not get_origin(
            main_type
        ), "List types with complex sub-types are not currently supported"
        is_list = True
    elif lenient_issubclass(origin, tuple):
        types = []
        for type_ in get_args(main_type):
            assert not get_origin(
                type_
            ), "Tuple types with complex sub-types are not currently supported"
            types.append(
                get_click_type(annotation=type_, parameter_info=parameter_info)
            )
        parameter_type = tuple(types)
        is_tuple = True
    return main_type, is_list, is_tuple, parameter_type
