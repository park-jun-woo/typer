# ff:type feature=completion type=model
# ff:what Enum defining supported shell types for completion
from enum import Enum


class Shells(str, Enum):
    bash = "bash"
    zsh = "zsh"
    fish = "fish"
    powershell = "powershell"
    pwsh = "pwsh"
