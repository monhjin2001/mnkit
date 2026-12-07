import contextlib
import io
import unittest

from mnkit.cli import main


class TestCLI(unittest.TestCase):
    def _run_cli(self, argv: list[str]) -> tuple[int, str, str]:
        stdout = io.StringIO()
        stderr = io.StringIO()
        with contextlib.redirect_stdout(stdout), contextlib.redirect_stderr(stderr):
            code = main(argv)
        return code, stdout.getvalue().strip(), stderr.getvalue().strip()

    def test_translit_command(self) -> None:
        code, out, _ = self._run_cli(["translit", "Хөвсгөл"])
        self.assertEqual(code, 0)
        self.assertEqual(out, "Khövsgöl")

        code, out, _ = self._run_cli(["translit", "Хөвсгөл", "--ascii"])
        self.assertEqual(code, 0)
        self.assertEqual(out, "Khovsgol")

        code, out, _ = self._run_cli(["translit", "Ulaanbaatar", "--to", "cyrillic"])
        self.assertEqual(code, 0)
        self.assertEqual(out, "Улаанбаатар")

    def test_number_command(self) -> None:
        code, out, _ = self._run_cli(["number", "2026"])
        self.assertEqual(code, 0)
        self.assertEqual(out, "хоёр мянга хорин зургаа")

        code, out, _ = self._run_cli(["number", "100.50", "--mnt"])
        self.assertEqual(code, 0)
        self.assertEqual(out, "нэг зуун төгрөг тавин мөнгө")

        code, _, err = self._run_cli(["number", "100.50"])
        self.assertEqual(code, 2)
        self.assertIn("integer value required", err)

    def test_normalize_and_harmony_commands(self) -> None:
        code, out, _ = self._run_cli(["normalize", "Python  Mонгол  Єдєр"])
        self.assertEqual(code, 0)
        self.assertEqual(out, "Python Монгол Өдөр")

        code, out, _ = self._run_cli(["harmony", "Монгол"])
        self.assertEqual(code, 0)
        self.assertEqual(out, "masculine")

    def test_date_command(self) -> None:
        code, out, _ = self._run_cli(["date", "2026-12-07"])
        self.assertEqual(code, 0)
        self.assertEqual(out, "2026 оны 12 дугаар сарын 7")

        code, out, _ = self._run_cli(["date", "2026-12-07", "--style", "words"])
        self.assertEqual(code, 0)
        self.assertEqual(
            out, "хоёр мянга хорин зургаан оны арван хоёрдугаар сарын долоо"
        )

        code, out, _ = self._run_cli(["date", "2026-12-07", "--weekday"])
        self.assertEqual(code, 0)
        self.assertEqual(out, "Даваа")

        code, _, err = self._run_cli(["date", "not-a-date"])
        self.assertEqual(code, 2)
        self.assertIn("Invalid ISO date string", err)

    def test_suffix_command(self) -> None:
        code, out, _ = self._run_cli(["suffix", "Хөвсгөл", "--case", "ablative"])
        self.assertEqual(code, 0)
        self.assertEqual(out, "Хөвсгөлөөс")

        code, out, _ = self._run_cli(["suffix", "Монгол", "--case", "comitative"])
        self.assertEqual(code, 0)
        self.assertEqual(out, "Монголтой")

        code, out, _ = self._run_cli(["suffix", "Улаанбаатар", "--case", "dative"])
        self.assertEqual(code, 0)
        self.assertEqual(out, "Улаанбаатарт")


if __name__ == "__main__":
    unittest.main()
