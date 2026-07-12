"""Domain models used throughout the gcore library."""

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True, slots=True)
class CoreDump:
    """Represents a discovered core dump.

    Attributes:
        path: Absolute path to the core dump.
        pid: Process ID of the crashed process.
    """

    path: Path
    pid: int

@dataclass(frozen=True, slots=True)
class CoreMetadata:
    """Metadata extracted from a core dump.

    Attributes:
        executable: Absolute path to the crashed executable.
    """
    executable: Path
    signal: str | None = None
    architecture: str | None = None
    command_line: str | None = None
    cwd: Path | None = None
