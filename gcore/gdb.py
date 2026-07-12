"""GDB integration."""

import subprocess
import os
from .models import CoreDump, CoreMetadata

GDB = os.environ.get("GCORE_GDB", "gdb")

def launch(core: CoreDump, metadata: CoreMetadata) -> None:
    """Launch GDB."""

    subprocess.run(
        [
            GDB,
            str(metadata.executable),
            str(core.path),
        ],
        check=True,
    )
