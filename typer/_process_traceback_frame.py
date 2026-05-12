# ff:func feature=core type=util control=sequence
# ff:what Process a single traceback frame, hiding line for internal libraries
import traceback
from traceback import FrameSummary


def _process_traceback_frame(
    *,
    frame: FrameSummary,
    stack: list[FrameSummary],
    internal_dir_names: list[str],
    pretty_exceptions_short: bool,
) -> None:
    if any(frame.filename.startswith(path) for path in internal_dir_names):
        if not pretty_exceptions_short:
            stack.append(
                traceback.FrameSummary(
                    filename=frame.filename,
                    lineno=frame.lineno,
                    name=frame.name,
                    line="",
                )
            )
    else:
        stack.append(frame)
