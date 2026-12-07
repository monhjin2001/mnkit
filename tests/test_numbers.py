from decimal import Decimal
import unittest

from mnkit.numbers import MAX_NUMBER, mnt_to_words, number_to_words


class TestNumbers(unittest.TestCase):
    def test_basic_numbers(self) -> None:
        cases = {
            0: "тэг",
            1: "нэг",
            5: "тав",
            10: "арав",
            15: "арван тав",
            20: "хорь",
            42: "дөчин хоёр",
            100: "нэг зуу",
            105: "нэг зуун тав",
            210: "хоёр зуун арав",
            999: "есөн зуун ерэн ес",
            1000: "нэг мянга",
            2026: "хоёр мянга хорин зургаа",
            20000: "хорин мянга",
            350000: "гурван зуун тавин мянга",
            1234567: "нэг сая хоёр зуун гучин дөрвөн мянга таван зуун жаран долоо",
            1_000_000_000: "нэг тэрбум",
            1_000_000_000_000: "нэг их наяд",
        }
        for num, expected in cases.items():
            with self.subTest(num=num):
                self.assertEqual(number_to_words(num), expected)

    def test_negative_numbers(self) -> None:
        self.assertEqual(number_to_words(-42), "хасах дөчин хоёр")
        self.assertEqual(number_to_words(-100), "хасах нэг зуу")

    def test_attributive_mode(self) -> None:
        self.assertEqual(number_to_words(5000, attributive=True), "таван мянган")
        self.assertEqual(number_to_words(1500, attributive=True), "нэг мянга таван зуун")
        self.assertEqual(number_to_words(100, attributive=True), "нэг зуун")

    def test_mnt_to_words(self) -> None:
        self.assertEqual(mnt_to_words(0), "тэг төгрөг")
        self.assertEqual(mnt_to_words(5000), "таван мянган төгрөг")
        self.assertEqual(mnt_to_words(100.50), "нэг зуун төгрөг тавин мөнгө")
        self.assertEqual(mnt_to_words(Decimal("1000000")), "нэг сая төгрөг")
        self.assertEqual(mnt_to_words("0.25"), "хорин таван мөнгө")
        self.assertEqual(mnt_to_words(-50), "хасах тавин төгрөг")

    def test_invalid_inputs(self) -> None:
        with self.assertRaises(TypeError):
            number_to_words(True)
        with self.assertRaises(TypeError):
            number_to_words(3.14)  # type: ignore[arg-type]
        with self.assertRaises(ValueError):
            number_to_words(MAX_NUMBER + 1)
        with self.assertRaises(TypeError):
            mnt_to_words(False)
        with self.assertRaises(ValueError):
            mnt_to_words("not-a-number")
        with self.assertRaises(ValueError):
            mnt_to_words(float("nan"))


if __name__ == "__main__":
    unittest.main()
