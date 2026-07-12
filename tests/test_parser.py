from pathlib import Path

from gcore.parser import parse_core_filename


def test_parse_filename() -> None:
    core = parse_core_filename(
        Path("/tmp/core.crackme0x00.13673")
    )

    assert core.pid == 13673
    assert core.path.name == "core.crackme0x00.13673"
