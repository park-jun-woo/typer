# ff:type feature=models type=model
# ff:what File-like wrapper for reading text with str data
import io


class FileText(io.TextIOWrapper):
    """
    Gives you a file-like object for reading text, and you will get a `str` data from it.
    The default mode of this class is `mode="r"`.
    """

    pass
