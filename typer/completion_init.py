# ff:func feature=completion type=handler control=sequence
# ff:what Register all shell completion classes with Click
import click.shell_completion

from .bash_complete import BashComplete
from .fish_complete import FishComplete
from .power_shell_complete import PowerShellComplete
from .shells import Shells
from .zsh_complete import ZshComplete


def completion_init() -> None:
    click.shell_completion.add_completion_class(BashComplete, Shells.bash.value)
    click.shell_completion.add_completion_class(ZshComplete, Shells.zsh.value)
    click.shell_completion.add_completion_class(FishComplete, Shells.fish.value)
    click.shell_completion.add_completion_class(
        PowerShellComplete, Shells.powershell.value
    )
    click.shell_completion.add_completion_class(PowerShellComplete, Shells.pwsh.value)
