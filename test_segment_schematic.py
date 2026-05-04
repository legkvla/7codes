import unittest

from converter import decode_segment_bits, render_segment_schematic
from segment_schematic import parse_hex_byte


class SegmentSchematicTests(unittest.TestCase):
    def test_decode_segment_bits(self) -> None:
        self.assertEqual(
            decode_segment_bits(0x7D),
            {
                "a": 1,
                "b": 0,
                "c": 1,
                "d": 1,
                "e": 1,
                "f": 1,
                "g": 1,
            },
        )

    def test_render_segment_schematic(self) -> None:
        self.assertEqual(
            render_segment_schematic(0x7D),
            "\n".join(
                [
                    "      1",
                    "     ---",
                    "  1 |   | 0",
                    "    |   |",
                    "      1",
                    "     ---",
                    "  1 |   | 1",
                    "    |   |",
                    "      1",
                    "     ---",
                ]
            ),
        )

    def test_parse_hex_byte(self) -> None:
        self.assertEqual(parse_hex_byte("7D"), 0x7D)
        self.assertEqual(parse_hex_byte("0x7D"), 0x7D)

    def test_parse_hex_byte_rejects_out_of_range(self) -> None:
        with self.assertRaises(ValueError):
            parse_hex_byte("1FF")


if __name__ == "__main__":
    unittest.main()
