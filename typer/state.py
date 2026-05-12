# ff:type feature=cli type=model
# ff:what Mutable state container for CLI app, func, file, and module paths
from pathlib import Path


class State:
    def __init__(self) -> None:
        self.app: str | None = None
        self.func: str | None = None
        self.file: Path | None = None
        self.module: str | None = None


state = State()
