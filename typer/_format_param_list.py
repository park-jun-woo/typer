# ff:func feature=cli type=formatter control=iteration dimension=1
# ff:what Format a list of parameter name-help pairs as Markdown bullet points
from ._parse_html import _parse_html


def _format_param_list(
    *,
    params: list[tuple[str, str]],
    to_parse: bool,
) -> str:
    docs = ""
    for name, help_text in params:
        docs += f"* `{name}`"
        if help_text:
            docs += f": {_parse_html(to_parse, help_text)}"
        docs += "\n"
    return docs
