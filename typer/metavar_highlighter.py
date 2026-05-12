# ff:type feature=rich type=model
# ff:what MetavarHighlighter

from rich.highlighter import RegexHighlighter


class MetavarHighlighter(RegexHighlighter):
    highlights = [
        r"^(?P<metavar_sep>(\[|<))",
        r"(?P<metavar_sep>\|)",
        r"(?P<metavar_sep>(\]|>))(\.\.\.)?$",
    ]
