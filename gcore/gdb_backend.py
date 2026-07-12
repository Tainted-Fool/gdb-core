"""GDB metadata backend."""

import subprocess
import os
from pathlib import Path

from .models import CoreDump, CoreMetadata
from .exceptions import MetadataError

GDB = os.environ.get("GCORE_GDB", "gdb")

class GDBBackend:
    """Metadata backend implemented using GDB."""

    def read(self, core: CoreDump) -> CoreMetadata:
        result = subprocess.run(
            [
                GDB,
                "-batch",
                "-c",
                str(core.path),
                "-ex",
                "info files",
            ],
            capture_output=True,
            text=True,
            check=True,
        )

        executable = None

        for line in result.stdout.splitlines():
            if line.startswith("Symbols from "):
                executable = Path(line.split('"')[1])
                break

        if executable is None:
            raise MetadataError("Unable to determine executable.")

        return CoreMetadata(executable=executable)
