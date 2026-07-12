"""Launch external debugging tools."""

import subprocess

from .models import CoreDump


def launch_gdb(core: CoreDump, executable: str | None = None) -> None:
    """Launch GDB with a core dump."""
    target = executable or core.executable

    subprocess.run(
        ["gdb", target, str(core.path)],
        check=True,
    )
