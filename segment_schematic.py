#!/usr/bin/env python3
"""Render a 7-segment hex byte as an ASCII schematic."""

from __future__ import annotations

import argparse

from converter import render_segment_schematic


def parse_hex_byte(text: str) -> int:
    """Parse one hex byte in forms like 7D or 0x7D."""
    value = int(text, 16)
    if not 0 <= value <= 0xFF:
        raise ValueError(f"Hex byte out of range: {text!r}")
    return value


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Render one hex byte as a 7-segment ASCII schematic."
    )
    parser.add_argument("value", help="Hex byte, for example 7D or 0x7D")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    print(render_segment_schematic(parse_hex_byte(args.value)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
