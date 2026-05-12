# ff:type feature=models type=model
# ff:what File-like wrapper for writing text data
from .file_text import FileText


class FileTextWrite(FileText):
    """
    You can use this class for writing text. Alternatively, you can use `FileText` with `mode="w"`.
    The default mode of this class is `mode="w"`.
    """

    pass
