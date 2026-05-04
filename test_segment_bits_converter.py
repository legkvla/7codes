import unittest

from converter import (
    encode_segment_bits_char,
    encode_segment_bits_text,
    encode_segment_bits_text_to_hex,
    format_hex_lines,
)


class SegmentBitsConverterTests(unittest.TestCase):
    def test_digit_encoding(self) -> None:
        self.assertEqual(encode_segment_bits_char("0"), 0x3F)
        self.assertEqual(encode_segment_bits_char("1"), 0x06)
        self.assertEqual(encode_segment_bits_char("8"), 0x7F)

    def test_letter_encoding_is_case_insensitive(self) -> None:
        self.assertEqual(encode_segment_bits_char("A"), 0x77)
        self.assertEqual(encode_segment_bits_char("a"), 0x77)
        self.assertEqual(encode_segment_bits_char("Z"), 0x5B)

    def test_text_encoding_to_hex(self) -> None:
        self.assertEqual(encode_segment_bits_text_to_hex("A1"), "77 06")
        self.assertEqual(encode_segment_bits_text_to_hex("Hi"), "76 06")

    def test_cli_format_wraps_at_16_values_per_line(self) -> None:
        encoded = encode_segment_bits_text("0123456789ABCDEF0")
        self.assertEqual(
            format_hex_lines(encoded),
            "3F 06 5B 4F 66 6D 7D 07\n7F 6F 77 7C 39 5E 79 71\n3F",
        )

    def test_unsupported_character_raises(self) -> None:
        with self.assertRaises(ValueError):
            encode_segment_bits_char("@")


if __name__ == "__main__":
    unittest.main()
