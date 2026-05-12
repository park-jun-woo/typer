# ff:type feature=models type=model
# ff:what File-like wrapper for reading binary data as bytes
import io


class FileBinaryRead(io.BufferedReader):
    """
    You can use this class to read binary data, receiving `bytes`.
    The default mode of this class is `mode="rb"`.
    """

    pass
