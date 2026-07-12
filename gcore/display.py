"""Display helpers."""

from .models import CoreDump, CoreMetadata


def print_metadata(
    core: CoreDump,
    metadata: CoreMetadata,
) -> None:
    """Display metadata."""

    print()

    print("Core Dump")
    print("---------")

    print(f"Executable : {metadata.executable}")
    print(f"PID        : {core.pid}")
    print(f"Core       : {core.path}")

    if metadata.signal:
        print(f"Signal     : {metadata.signal}")

    if metadata.architecture:
        print(f"Architecture : {metadata.architecture}")

    if metadata.cwd:
        print(f"CWD        : {metadata.cwd}")
