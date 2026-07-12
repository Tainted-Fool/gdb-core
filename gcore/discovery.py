"""Core dump discovery."""

import os
from pathlib import Path
from .models import CoreDump
from .parser import parse_core_filename
from .exceptions import CoreNotFoundError


DEFAULT_CORE_DIR = Path(
        os.environ.get("GCORE_DIR", "/tmp")
)


def discover(core_dir: Path = DEFAULT_CORE_DIR) -> list[CoreDump]:
    """Discover available core dumps.

    Args:
        core_dir: Directory to search.

    Returns:
        A list of discovered core dumps sorted newest-first.
    """
    dumps: list[CoreDump] = []

    for path in core_dir.glob("core.*.*"):
        try:
            dumps.append(parse_core_filename(path))
        except ValueError:
            continue


    dumps.sort(
        key=lambda core: core.path.stat().st_mtime,
        reverse=True,
    )

    return dumps


def discover_latest(core_dir: Path = DEFAULT_CORE_DIR) -> CoreDump:
    """Return the newest available core dump.

    Raises:
        FileNotFoundError: No core dumps were found.
    """
    dumps = discover(core_dir)

    if not dumps:
        raise CoreNotFoundError(
            f"No core dumps found in '{core_dir}'."
        )

    return dumps[0]


def list_cores(core_dir: Path = DEFAULT_CORE_DIR) -> list[CoreDump]:
    """Return all discovered core dumps."""
    return discover(core_dir)
