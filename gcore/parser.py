"""Core dump filename parsing."""

from pathlib import Path

from .models import CoreDump


def parse_core_filename(path: Path) -> CoreDump:
    """Create a CoreDump from a core dump filename.

    Expected format:

        core.%e.%p = core.<executable>.<pid>

    Args:
        path: Path to a core dump.

    Returns:
        Parsed CoreDump.

    Raises:
        ValueError: Filename is not recognized.
    """
    try:
        _, executable, pid = path.name.rsplit(".", maxsplit=2)
    except ValueError as exc:
        raise ValueError(
            f"Invalid core dump filename: '{path.name}'."
        ) from exc

    return CoreDump(
        path=path.resolve(),
        pid=int(pid),
    )
