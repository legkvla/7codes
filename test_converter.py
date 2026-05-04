import unittest

from converter import encode_char, encode_text, encode_text_to_hex, format_hex_lines


class ConverterTests(unittest.TestCase):
    def test_digit_encoding(self) -> None:
        self.assertEqual(encode_char("0"), 0x20)
        self.assertEqual(encode_char("1"), 0x05)
        self.assertEqual(encode_char("8"), 0x40)

    def test_letter_encoding_is_case_insensitive(self) -> None:
        self.assertEqual(encode_char("A"), 0x4C)
        self.assertEqual(encode_char("a"), 0x4C)
        self.assertEqual(encode_char("Z"), 0x76)

    def test_text_encoding_to_hex(self) -> None:
        self.assertEqual(encode_text_to_hex("A1"), "4C 05")
        self.assertEqual(encode_text_to_hex("Hi"), "4D 05")

    def test_cli_format_wraps_at_16_values_per_line(self) -> None:
        encoded = encode_text("0123456789ABCDEF0")
        self.assertEqual(
            format_hex_lines(encoded),
            "20 05 76 68 55 5B 43 04\n40 58 4C 42 25 71 45 49\n20",
        )

    def test_unsupported_character_raises(self) -> None:
        with self.assertRaises(ValueError):
            encode_char("@")


if __name__ == "__main__":
    unittest.main()
