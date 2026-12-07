import unittest

from mnkit.translit import cyrillic_to_latin, latin_to_cyrillic


class TestTranslit(unittest.TestCase):
    def test_cyrillic_to_latin_title_and_mixed_case(self) -> None:
        self.assertEqual(cyrillic_to_latin("Хөвсгөл"), "Khövsgöl")
        self.assertEqual(cyrillic_to_latin("Чингис"), "Chingis")
        self.assertEqual(cyrillic_to_latin("Улаанбаатар"), "Ulaanbaatar")
        self.assertEqual(cyrillic_to_latin("Цагаан сар"), "Tsagaan sar")
        self.assertEqual(cyrillic_to_latin("Шинэ жил"), "Shine jil")

    def test_cyrillic_to_latin_all_caps_digraphs(self) -> None:
        self.assertEqual(cyrillic_to_latin("ХӨВСГӨЛ"), "KHÖVSGÖL")
        self.assertEqual(cyrillic_to_latin("ЧИНГИС"), "CHINGIS")
        self.assertEqual(cyrillic_to_latin("ЦЭЦЭРЛЭГ"), "TSETSERLEG")
        self.assertEqual(cyrillic_to_latin("ЯАРМАГ"), "YAARMAG")

    def test_cyrillic_to_latin_ascii_only(self) -> None:
        self.assertEqual(cyrillic_to_latin("Хөвсгөл", ascii_only=True), "Khovsgol")
        self.assertEqual(cyrillic_to_latin("Үндэс", ascii_only=True), "Undes")
        self.assertEqual(cyrillic_to_latin("ӨГЛӨӨ", ascii_only=True), "OGLOO")

    def test_hard_and_soft_signs(self) -> None:
        self.assertEqual(cyrillic_to_latin("объект"), "obyekt")
        self.assertEqual(cyrillic_to_latin("морь"), "mori")

    def test_latin_to_cyrillic(self) -> None:
        self.assertEqual(latin_to_cyrillic("Ulaanbaatar"), "Улаанбаатар")
        self.assertEqual(latin_to_cyrillic("Khövsgöl"), "Хөвсгөл")
        self.assertEqual(latin_to_cyrillic("KHÖVSGÖL"), "ХӨВСГӨЛ")
        self.assertEqual(latin_to_cyrillic("khoevsgel"), "хөвсгэл")
        self.assertEqual(latin_to_cyrillic("Chingis"), "Чингис")
        self.assertEqual(latin_to_cyrillic("shch"), "щ")
        self.assertEqual(latin_to_cyrillic("üü"), "үү")

    def test_preserves_punctuation_and_digits(self) -> None:
        self.assertEqual(cyrillic_to_latin("Он: 2026!"), "On: 2026!")
        self.assertEqual(latin_to_cyrillic("On: 2026!"), "Он: 2026!")

    def test_invalid_type_raises(self) -> None:
        with self.assertRaises(TypeError):
            cyrillic_to_latin(123)  # type: ignore[arg-type]
        with self.assertRaises(TypeError):
            latin_to_cyrillic(None)  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
