"""Metadata facade."""

from .gdb_backend import GDBBackend
from .models import CoreDump, CoreMetadata

_backend = GDBBackend()


def read_metadata(core: CoreDump) -> CoreMetadata:
    """Read metadata for a core dump."""
    return _backend.read(core)
