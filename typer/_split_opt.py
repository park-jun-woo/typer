# ff:func feature=core type=parser control=sequence
# ff:what Parse a Click option string into its prefix and name parts
def _split_opt(opt: str) -> tuple[str, str]:
    first = opt[:1]
    if first.isalnum():
        return "", opt
    if opt[1:2] == first:
        return opt[:2], opt[2:]
    return first, opt[1:]
