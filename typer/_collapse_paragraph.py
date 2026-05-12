# ff:func feature=rich type=formatter control=sequence
# ff:what Collapse single linebreaks in a paragraph, preserving backspace-prefixed blocks


def _collapse_paragraph(x: str) -> str:
    if not x.startswith("\b"):
        return x.replace("\n", " ").strip()
    return "{}\n".format(x.strip("\b\n"))
