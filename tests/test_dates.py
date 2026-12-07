from datetime import date, datetime
import unittest

from mnkit.dates import format_mongolian_date, month_name, weekday_name


class TestDates(unittest.TestCase):
    def test_month_name(self) -> None:
        self.assertEqual(month_name(1), "нэгдүгээр сар")
        self.assertEqual(month_name(4), "дөрөвдүгээр сар")
        self.assertEqual(month_name(9), "есдүгээр сар")
        self.assertEqual(month_name(11), "арван нэгдүгээр сар")
        self.assertEqual(month_name(12), "арван хоёрдугаар сар")

    def test_weekday_name_styles(self) -> None:
        # 2026-12-07 is a Monday
        self.assertEqual(weekday_name(date(2026, 12, 7)), "Даваа")
        self.assertEqual(weekday_name("2026-12-07"), "Даваа")
        self.assertEqual(weekday_name(datetime(2026, 12, 13, 10, 30)), "Ням")
        self.assertEqual(
            weekday_name("2026-12-07", style="numeric"), "Нэг дэх өдөр"
        )
        self.assertEqual(
            weekday_name("2026-12-12", style="numeric"), "Хагас сайн өдөр"
        )
        self.assertEqual(
            weekday_name("2026-12-13", style="numeric"), "Бүтэн сайн өдөр"
        )

    def test_format_mongolian_date_numeric(self) -> None:
        self.assertEqual(
            format_mongolian_date(date(2026, 12, 7)),
            "2026 оны 12 дугаар сарын 7",
        )
        self.assertEqual(
            format_mongolian_date("2026-01-15"),
            "2026 оны 1 дүгээр сарын 15",
        )
        self.assertEqual(
            format_mongolian_date("2026-11-01"),
            "2026 оны 11 дүгээр сарын 1",
        )

    def test_format_mongolian_date_words(self) -> None:
        self.assertEqual(
            format_mongolian_date(date(2026, 12, 7), style="words"),
            "хоёр мянга хорин зургаан оны арван хоёрдугаар сарын долоо",
        )
        self.assertEqual(
            format_mongolian_date(date(2000, 1, 1), style="words"),
            "хоёр мянган оны нэгдүгээр сарын нэг",
        )

    def test_invalid_inputs(self) -> None:
        with self.assertRaises(TypeError):
            month_name(True)
        with self.assertRaises(ValueError):
            month_name(13)
        with self.assertRaises(ValueError):
            format_mongolian_date("2026-99-99")
        with self.assertRaises(ValueError):
            format_mongolian_date("2026-12-07", style="short")
        with self.assertRaises(ValueError):
            weekday_name("2026-12-07", style="short")
        with self.assertRaises(TypeError):
            format_mongolian_date(20261207)  # type: ignore[arg-type]


if __name__ == "__main__":
    unittest.main()
