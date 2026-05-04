#!/usr/bin/env python3
"""Encode Latin letters and digits as direct 7-segment hex bitmasks."""

from __future__ import annotations

import argparse

from converter import encode_segment_bits_text, format_hex_lines


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Encode letters and digits as direct 7-segment hex bitmasks."
    )
    parser.add_argument("text", help="Input string to encode")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    print(format_hex_lines(encode_segment_bits_text(args.text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
