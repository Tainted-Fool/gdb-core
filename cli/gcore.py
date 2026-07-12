"""
Command-line interface for gcore.

This module owns:

    - argument parsing
    - user interaction
    - terminal output

It intentionally does NOT contain any business logic.
"""

import argparse
from gcore.discovery import discover_latest
from gcore.metadata import read_metadata
# from gcore.launcher import launch_gdb
from gcore.gdb import launch
from gcore.display import print_metadata

DESCRIPTION = "gdb-core — exploit-dev core dump inspector"

EPILOG = r"""
EXAMPLES
  gdb-core                                  →  launch gdb with the latest core dump
"""


def build_parser() -> argparse.ArgumentParser:
    """Constructs and returns the argument parser."""
    parser = argparse.ArgumentParser(
        prog="gdb-core",
        description=DESCRIPTION,
        epilog=EPILOG,
        formatter_class=argparse.RawDescriptionHelpFormatter,
        add_help=False,
    )

    parser.add_argument(
        "executable",
        nargs="?",
        help="Override executable path."
    )

    parser.add_argument(
        "command",
        nargs="?",
        choices=[
            "inspect",
            "list",
        ]
    )

    return parser

def main() -> None:
    """Run the gcore command-line interface."""
    try:
        core = discover_latest()
    except FileNotFoundError as e:
        print(f"Error: {e}")
        return

    parser = build_parser()
    args   = parser.parse_args()
    metadata = read_metadata(core)

    # print(f"Core dump: {core.path}")
    # print(f"PID: {core.pid}")
    # print(f"Executable: {metadata.executable}")

    # launch_gdb(core)
    # subprocess.run(
    #         [
    #             "gdb",
    #             str(core.path),
    #         ],
    #         check=True
    #     )

    # if args.command == "inspect":
    #     print(f"Executable   : {metadata.executable}")
    #     print(f"Core         : {core.path}")
    #     print(f"PID          : {core.pid}")
    #     return
    #
    # if args.command == "list":
    #     for index, core in enumerate(list_cores(), start=1):
    #         print(
    #             f"{index:2}  "
    #             f"{core.pid:6}  "
    #             f"{core.path.name}"
    #         )
    #     return

    print_metadata(core, metadata)
    launch(core, metadata)
