import unittest

from mnkit.suffix import (
    attach_ablative,
    attach_comitative,
    attach_dative,
    attach_instrumental,
    detect_harmony_group,
)


class TestSuffix(unittest.TestCase):
    def test_detect_harmony_group(self) -> None:
        self.assertEqual(detect_harmony_group("Улаанбаатар"), "а")
        self.assertEqual(detect_harmony_group("улс"), "а")
        self.assertEqual(detect_harmony_group("Монгол"), "о")
        self.assertEqual(detect_harmony_group("Хөвсгөл"), "ө")
        self.assertEqual(detect_harmony_group("гэр"), "э")
        self.assertEqual(detect_harmony_group("бичиг"), "э")

    def test_attach_ablative(self) -> None:
        self.assertEqual(attach_ablative("Улаанбаатар"), "Улаанбаатараас")
        self.assertEqual(attach_ablative("Монгол"), "Монголоос")
        self.assertEqual(attach_ablative("Хөвсгөл"), "Хөвсгөлөөс")
        self.assertEqual(attach_ablative("гэр"), "гэрээс")
        self.assertEqual(attach_ablative("далай"), "далайгаас")
        self.assertEqual(attach_ablative("кино"), "киногоос")
        self.assertEqual(attach_ablative("дүү"), "дүүгээс")
        self.assertEqual(attach_ablative("МОНГОЛ"), "МОНГОЛООС")

    def test_attach_instrumental(self) -> None:
        self.assertEqual(attach_instrumental("гар"), "гараар")
        self.assertEqual(attach_instrumental("Монгол"), "Монголоор")
        self.assertEqual(attach_instrumental("Хөвсгөл"), "Хөвсгөлөөр")
        self.assertEqual(attach_instrumental("гэр"), "гэрээр")
        self.assertEqual(attach_instrumental("далай"), "далайгаар")
        self.assertEqual(attach_instrumental("кино"), "киногоор")

    def test_attach_comitative(self) -> None:
        self.assertEqual(attach_comitative("Улаанбаатар"), "Улаанбаатартай")
        self.assertEqual(attach_comitative("Монгол"), "Монголтой")
        self.assertEqual(attach_comitative("Хөвсгөл"), "Хөвсгөлтэй")
        self.assertEqual(attach_comitative("гэр"), "гэртэй")
        self.assertEqual(attach_comitative("бичиг"), "бичигтэй")

    def test_attach_dative(self) -> None:
        self.assertEqual(attach_dative("Монгол"), "Монголд")
        self.assertEqual(attach_dative("далай"), "далайд")
        self.assertEqual(attach_dative("зам"), "замд")
        self.assertEqual(attach_dative("Улаанбаатар"), "Улаанбаатарт")
        self.assertEqual(attach_dative("гэр"), "гэрт")
        self.assertEqual(attach_dative("цаг"), "цагт")
        self.assertEqual(attach_dative("багш"), "багшид")
        self.assertEqual(attach_dative("хот"), "хотод")
        self.assertEqual(attach_dative("мод"), "модод")
        self.assertEqual(attach_dative("улс"), "улсад")
        self.assertEqual(attach_dative("ах"), "ахад")

    def test_invalid_inputs(self) -> None:
        with self.assertRaises(TypeError):
            detect_harmony_group(123)  # type: ignore[arg-type]
        with self.assertRaises(ValueError):
            attach_ablative("   ")
        with self.assertRaises(ValueError):
            attach_dative("")


if __name__ == "__main__":
    unittest.main()
