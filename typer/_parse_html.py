# ff:func feature=cli type=formatter control=sequence
# ff:what Convert rich markup text to HTML if rich rendering is enabled


def _parse_html(to_parse: bool, input_text: str) -> str:
    if not to_parse:
        return input_text
    from . import rich_utils

    return rich_utils.rich_to_html(input_text)
