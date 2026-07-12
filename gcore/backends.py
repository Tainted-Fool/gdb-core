"""Backend interfaces."""

from typing import Protocol

from .models import CoreDump, CoreMetadata


class MetadataBackend(Protocol):
    """Protocol implemented by metadata providers."""

    def read(self, core: CoreDump) -> CoreMetadata:
        """Read metadata from a core dump."""
