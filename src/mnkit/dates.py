"""Mongolian date, month, and weekday formatting."""

from __future__ import annotations

from datetime import date, datetime
from typing import Union

from mnkit.numbers import number_to_words

DateInput = Union[date, datetime, str]

_MONTH_ORDINALS = {
    1: "нэгдүгээр",
    2: "хоёрдугаар",
    3: "гуравдугаар",
    4: "дөрөвдүгээр",
    5: "тавдугаар",
    6: "зургаадугаар",
    7: "долоодугаар",
    8: "наймдугаар",
    9: "есдүгээр",
    10: "аравдугаар",
    11: "арван нэгдүгээр",
    12: "арван хоёрдугаар",
}

_FRONT_ORDINAL_MONTHS = frozenset({1, 4, 9, 11})

_WEEKDAYS_STANDARD = (
    "Даваа",
    "Мягмар",
    "Лхагва",
    "Пүрэв",
    "Баасан",
    "Бямба",
    "Ням",
)

_WEEKDAYS_NUMERIC = (
    "Нэг дэх өдөр",
    "Хоёр дахь өдөр",
    "Гурав дахь өдөр",
    "Дөрөв дэх өдөр",
    "Тав дахь өдөр",
    "Хагас сайн өдөр",
    "Бүтэн сайн өдөр",
)


def _coerce_date(value: DateInput) -> date:
    """Convert a date, datetime, or ISO YYYY-MM-DD string to a ``date``."""
    if isinstance(value, datetime):
        return value.date()
    if isinstance(value, date):
        return value
    if isinstance(value, str):
        try:
            return date.fromisoformat(value.strip())
        except ValueError as exc:
            raise ValueError(f"Invalid ISO date string: {value!r}") from exc
    raise TypeError("date value must be a datetime.date, datetime.datetime, or ISO str")


def month_name(month: int) -> str:
    """Return the Mongolian ordinal month name (e.g. ``нэгдүгээр сар``)."""
    if isinstance(month, bool) or not isinstance(month, int):
        raise TypeError("month must be an int (not bool)")
    if not 1 <= month <= 12:
        raise ValueError("month must be between 1 and 12")
    return f"{_MONTH_ORDINALS[month]} сар"


def weekday_name(d: DateInput, *, style: str = "standard") -> str:
    """Return the Mongolian weekday name for a date.

    Args:
        d: ``date``, ``datetime``, or ISO ``YYYY-MM-DD`` string.
        style: ``"standard"`` (Даваа..Ням) or ``"numeric"`` (Нэг дэх өдөр..).
    """
    parsed = _coerce_date(d)
    idx = parsed.weekday()
    if style == "standard":
        return _WEEKDAYS_STANDARD[idx]
    if style == "numeric":
        return _WEEKDAYS_NUMERIC[idx]
    raise ValueError(f"Unknown weekday style: {style!r}")


def format_mongolian_date(d: DateInput, *, style: str = "numeric") -> str:
    """Format a date in Mongolian.

    Args:
        d: ``date``, ``datetime``, or ISO ``YYYY-MM-DD`` string.
        style: ``"numeric"`` (e.g. ``2026 оны 12 дугаар сарын 7``) or
            ``"words"`` (e.g. ``хоёр мянга хорин зургаан оны арван хоёрдугаар сарын долоо``).
    """
    parsed = _coerce_date(d)
    if style == "numeric":
        suffix = "дүгээр" if parsed.month in _FRONT_ORDINAL_MONTHS else "дугаар"
        return f"{parsed.year} оны {parsed.month} {suffix} сарын {parsed.day}"
    if style == "words":
        year_words = number_to_words(parsed.year, attributive=True)
        month_words = _MONTH_ORDINALS[parsed.month]
        day_words = number_to_words(parsed.day)
        return f"{year_words} оны {month_words} сарын {day_words}"
    raise ValueError(f"Unknown date style: {style!r}")
