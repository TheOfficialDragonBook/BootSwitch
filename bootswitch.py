#!/usr/bin/env python3
"""BootSwitch entrypoint for packaged executable builds."""

from __future__ import annotations

import argparse
from pathlib import Path


VERSION = "0.1.0"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="BootSwitch",
        description="Small CLI stub that can be bundled into a standalone executable.",
    )
    parser.add_argument(
        "--version",
        action="store_true",
        help="Print version information.",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=None,
        help="Optional output file path. If provided, writes a simple status message.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()

    if args.version:
        print(f"BootSwitch {VERSION}")
        return 0

    message = "BootSwitch is packaged and ready to run."

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(message + "\n", encoding="utf-8")
        print(f"Wrote status to {args.output}")
        return 0

    print(message)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
