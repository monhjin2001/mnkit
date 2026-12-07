import unittest

from mnkit.normalize import (
    detect_vowel_harmony,
    is_cyrillic_mongolian,
    normalize_mongolian,
)


class TestNormalize(unittest.TestCase):
    def test_fix_legacy_characters(self) -> None:
        self.assertEqual(normalize_mongolian("Єдєр Їр"), "Өдөр Үр")
        self.assertEqual(normalize_mongolian("ºдºр ¿р"), "өдөр үр")

    def test_fix_homoglyphs_preserves_english_words(self) -> None:
        # Mixed Latin 'M', 'o', 'K' inside Cyrillic tokens should be repaired,
        # while pure English "Python" stays untouched.
        raw = "Python Mонгол  Хэл   Kод"
        self.assertEqual(normalize_mongolian(raw), "Python Монгол Хэл Код")

    def test_collapse_spaces_preserves_newlines(self) -> None:
        raw = "  Сайн   байна уу  \n   Баярлалаа\t\t!  "
        self.assertEqual(normalize_mongolian(raw), "Сайн байна уу\nБаярлалаа !")

    def test_detect_vowel_harmony(self) -> None:
        self.assertEqual(detect_vowel_harmony("Монгол"), "masculine")
        self.assertEqual(detect_vowel_harmony("Улаанбаатар"), "masculine")
        self.assertEqual(detect_vowel_harmony("Өглөө"), "feminine")
        self.assertEqual(detect_vowel_harmony("Хөвсгөл"), "feminine")
        self.assertEqual(detect_vowel_harmony("Бичиг"), "neutral")
        self.assertEqual(detect_vowel_harmony("Єглєє"), "feminine")

    def test_is_cyrillic_mongolian(self) -> None:
        self.assertTrue(is_cyrillic_mongolian("Сайн уу"))
        self.assertTrue(is_cyrillic_mongolian("Өглөө"))
        self.assertFalse(is_cyrillic_mongolian("Hello World 123"))


if __name__ == "__main__":
    unittest.main()
