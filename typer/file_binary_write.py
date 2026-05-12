# ff:type feature=models type=model
# ff:what File-like wrapper for writing binary data as bytes
import io


class FileBinaryWrite(io.BufferedWriter):
    """
    You can use this class to write binary data: you pass `bytes` to it instead of strings.
    The default mode of this class is `mode="wb"`.
    """

    pass
