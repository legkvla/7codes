#!/usr/bin/env python3
"""Encode Latin letters and digits as 7-segment Gray-code hex."""

from __future__ import annotations

import argparse
from typing import Dict, Iterable, List


# Segment order is a b c d e f g, stored in bits 0..6.
# Example: "abcedf" would set bits for the listed segments.
SEGMENTS_BY_CHAR: Dict[str, str] = {
    "0": "abcdef",
    "1": "bc",
    "2": "abdeg",
    "3": "abcdg",
    "4": "bcfg",
    "5": "acdfg",
    "6": "acdefg",
    "7": "abc",
    "8": "abcdefg",
    "9": "abcdfg",
    "A": "abcefg",
    "B": "cdefg",
    "C": "adef",
    "D": "bcdeg",
    "E": "adefg",
    "F": "aefg",
    "G": "acdef",
    "H": "bcefg",
    "I": "bc",
    "J": "bcde",
    "K": "aefg",
    "L": "def",
    "M": "abcef",
    "N": "abcef",
    "O": "abcdef",
    "P": "abefg",
    "Q": "abcfg",
    "R": "abcefg",
    "S": "acdfg",
    "T": "defg",
    "U": "bcdef",
    "V": "bcdef",
    "W": "bcdef",
    "X": "bcefg",
    "Y": "bcdfg",
    "Z": "abdeg",
    " ": "",
}


def segments_to_mask(segments: str) -> int:
    """Convert a segment string to a 7-bit mask."""
    mask = 0
    for segment in segments:
        mask |= 1 << (ord(segment) - ord("a"))
    return mask


SEGMENT_MASKS: Dict[str, int] = {
    char: segments_to_mask(segments)
    for char, segments in SEGMENTS_BY_CHAR.items()
}


def to_gray_code(value: int) -> int:
    """Convert an integer to Gray code."""
    return value ^ (value >> 1)


def encode_segment_bits_char(char: str) -> int:
    """Encode a single character as a direct 7-segment bitmask."""
    normalized = char.upper()
    if normalized not in SEGMENT_MASKS:
        raise ValueError(f"Unsupported character: {char!r}")
    return SEGMENT_MASKS[normalized]


def encode_segment_bits_text(text: str) -> List[int]:
    """Encode a full string as direct 7-segment bitmasks."""
    return [encode_segment_bits_char(char) for char in text]


def encode_segment_bits_text_to_hex(text: str) -> str:
    """Encode text and return uppercase hex bytes separated by spaces."""
    return " ".join(f"{value:02X}" for value in encode_segment_bits_text(text))


def encode_char(char: str) -> int:
    """Encode a single character as a Gray-coded 7-segment value."""
    return to_gray_code(encode_segment_bits_char(char))


def encode_text(text: str) -> List[int]:
    """Encode a full string as Gray-coded values."""
    return [encode_char(char) for char in text]


def encode_text_to_hex(text: str) -> str:
    """Encode text and return uppercase hex bytes separated by spaces."""
    return " ".join(f"{value:02X}" for value in encode_text(text))


def format_hex_lines(values: Iterable[int], per_line: int = 8) -> str:
    """Format encoded values as uppercase hex split across fixed-width lines."""
    hex_values = [f"{value:02X}" for value in values]
    return "\n".join(
        " ".join(hex_values[index:index + per_line])
        for index in range(0, len(hex_values), per_line)
    )


def decode_segment_bits(value: int) -> Dict[str, int]:
    """Decode one 7-segment byte into named segment states."""
    return {
        "a": (value >> 0) & 0x01,
        "b": (value >> 1) & 0x01,
        "c": (value >> 2) & 0x01,
        "d": (value >> 3) & 0x01,
        "e": (value >> 4) & 0x01,
        "f": (value >> 5) & 0x01,
        "g": (value >> 6) & 0x01,
    }


def render_segment_schematic(value: int) -> str:
    """Render a 7-segment byte as an ASCII schematic with edge labels."""
    bits = decode_segment_bits(value)
    return "\n".join(
        [
            f"      {bits['a']}",
            "     ---",
            f"  {bits['f']} |   | {bits['b']}",
            "    |   |",
            f"      {bits['g']}",
            "     ---",
            f"  {bits['e']} |   | {bits['c']}",
            "    |   |",
            f"      {bits['d']}",
            "     ---",
        ]
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Encode letters and digits as 7-segment Gray-code hex."
    )
    parser.add_argument("text", help="Input string to encode")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    print(format_hex_lines(encode_text(args.text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
