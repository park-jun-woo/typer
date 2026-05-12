# ff:func feature=cli type=formatter control=sequence
# ff:what Build Markdown documentation for args and opts parameter lists
from ._format_param_list import _format_param_list


def _build_params_docs(
    *,
    args: list[tuple[str, str]],
    opts: list[tuple[str, str]],
    to_parse: bool,
) -> str:
    docs = ""
    if args:
        docs += "**Arguments**:\n\n"
        docs += _format_param_list(params=args, to_parse=to_parse)
        docs += "\n"
    if opts:
        docs += "**Options**:\n\n"
        docs += _format_param_list(params=opts, to_parse=to_parse)
        docs += "\n"
    return docs
