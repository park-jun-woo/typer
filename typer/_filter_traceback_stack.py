# ff:func feature=core type=util control=iteration dimension=1
# ff:what Filter traceback frames, hiding internal library lines
from traceback import FrameSummary, StackSummary

from ._process_traceback_frame import _process_traceback_frame


def _filter_traceback_stack(
    *,
    tb_stack: StackSummary,
    internal_dir_names: list[str],
    pretty_exceptions_short: bool,
) -> list[FrameSummary]:
    stack: list[FrameSummary] = []
    for frame in tb_stack:
        _process_traceback_frame(
            frame=frame,
            stack=stack,
            internal_dir_names=internal_dir_names,
            pretty_exceptions_short=pretty_exceptions_short,
        )
    return stack
