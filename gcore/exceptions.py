"""Custom exceptions used throughout gcore."""


class GCoreError(Exception):
    """Base exception."""


class CoreNotFoundError(GCoreError):
    """No core dumps were found."""


class MetadataError(GCoreError):
    """Unable to extract metadata."""
