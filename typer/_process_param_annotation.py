# ff:func feature=utils type=resolver control=sequence
# ff:what Process a single function parameter annotation and resolve its default
import inspect
from typing import Any

from ._handle_typer_annotations import _handle_typer_annotations
from ._resolve_default_factory import _resolve_default_factory
from ._split_annotation_from_typer_annotations import (
    _split_annotation_from_typer_annotations,
)
from .models import ParameterInfo, ParamMeta
from .multiple_typer_annotations_error import MultipleTyperAnnotationsError


def _process_param_annotation(
    param: inspect.Parameter,
    type_hints: dict[str, Any],
) -> ParamMeta:
    annotation, typer_annotations = _split_annotation_from_typer_annotations(
        param.annotation,
    )
    if len(typer_annotations) > 1:
        raise MultipleTyperAnnotationsError(param.name)

    default = param.default
    if typer_annotations:
        default = _handle_typer_annotations(param, typer_annotations)
    elif param.name in type_hints:
        annotation = type_hints[param.name]

    if isinstance(default, ParameterInfo):
        default = _resolve_default_factory(param.name, default)

    return ParamMeta(name=param.name, default=default, annotation=annotation)
