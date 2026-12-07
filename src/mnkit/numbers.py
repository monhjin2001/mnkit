"""Mongolian number-to-words and MNT currency formatting."""

from __future__ import annotations

from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from typing import Union

MAX_NUMBER = 999_999_999_999_999

_UNITS = {
    1: "нэг",
    2: "хоёр",
    3: "гурав",
    4: "дөрөв",
    5: "тав",
    6: "зургаа",
    7: "долоо",
    8: "найм",
    9: "ес",
}

_UNITS_ATTR = {
    1: "нэг",
    2: "хоёр",
    3: "гурван",
    4: "дөрвөн",
    5: "таван",
    6: "зургаан",
    7: "долоон",
    8: "найман",
    9: "есөн",
}

_TENS = {
    1: "арав",
    2: "хорь",
    3: "гуч",
    4: "дөч",
    5: "тавь",
    6: "жар",
    7: "дал",
    8: "ная",
    9: "ер",
}

_TENS_ATTR = {
    1: "арван",
    2: "хорин",
    3: "гучин",
    4: "дөчин",
    5: "тавин",
    6: "жаран",
    7: "далан",
    8: "наян",
    9: "ерэн",
}

_SCALES = (
    (10**12, "их наяд", "их наяд"),
    (10**9, "тэрбум", "тэрбум"),
    (10**6, "сая", "сая"),
    (10**3, "мянга", "мянган"),
)


def _chunk_to_words(chunk: int, *, attributive: bool) -> str:
    """Convert an integer in 1..999 into Mongolian words."""
    parts: list[str] = []
    hundreds = chunk // 100
    rem = chunk % 100
    tens = rem // 10
    units = rem % 10

    if hundreds > 0:
        hundred_word = "зуун" if (rem > 0 or attributive) else "зуу"
        parts.append(f"{_UNITS_ATTR[hundreds]} {hundred_word}")

    if tens > 0:
        ten_word = _TENS_ATTR[tens] if (units > 0 or attributive) else _TENS[tens]
        parts.append(ten_word)

    if units > 0:
        unit_word = _UNITS_ATTR[units] if attributive else _UNITS[units]
        parts.append(unit_word)

    return " ".join(parts)


def number_to_words(n: int, *, attributive: bool = False) -> str:
    """Convert an integer to Mongolian words.

    Args:
        n: Integer between -999,999,999,999,999 and 999,999,999,999,999.
        attributive: When True, emit the attributive/modifying form (e.g.
            ``таван мянган`` instead of ``таван мянга``) suitable before nouns.

    Returns:
        Mongolian word representation of ``n``.
    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an int (not bool)")

    if abs(n) > MAX_NUMBER:
        raise ValueError(f"n must be between -{MAX_NUMBER} and {MAX_NUMBER}")

    if n == 0:
        return "тэг"

    if n < 0:
        return f"хасах {number_to_words(-n, attributive=attributive)}"

    parts: list[str] = []
    rem = n

    for scale_val, scale_word, scale_attr in _SCALES:
        if rem >= scale_val:
            quotient = rem // scale_val
            rem = rem % scale_val
            parts.append(_chunk_to_words(quotient, attributive=True))
            use_attr_scale = attributive and rem == 0
            parts.append(scale_attr if use_attr_scale else scale_word)

    if rem > 0:
        parts.append(_chunk_to_words(rem, attributive=attributive))

    return " ".join(parts)


def mnt_to_words(amount: Union[int, float, Decimal, str]) -> str:
    """Format a Mongolian Tugrik (MNT) amount in words (төгрөг, мөнгө).

    Args:
        amount: Monetary amount as int, float, Decimal, or numeric string.

    Returns:
        Formatted Mongolian currency string, e.g. ``"таван мянган төгрөг"``.
    """
    if isinstance(amount, bool):
        raise TypeError("amount must be a numeric value (not bool)")

    try:
        dec = amount if isinstance(amount, Decimal) else Decimal(str(amount))
    except (InvalidOperation, ValueError) as exc:
        raise ValueError(f"Invalid amount: {amount!r}") from exc

    if not dec.is_finite():
        raise ValueError("amount must be finite")

    rounded = dec.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    negative = rounded < 0
    abs_val = abs(rounded)

    tugrik = int(abs_val)
    mungu = int((abs_val - tugrik) * 100)

    if abs(tugrik) > MAX_NUMBER:
        raise ValueError(f"amount exceeds supported range ({MAX_NUMBER})")

    if tugrik == 0 and mungu == 0:
        return "тэг төгрөг"

    parts: list[str] = []
    if negative:
        parts.append("хасах")

    if tugrik > 0:
        parts.append(f"{number_to_words(tugrik, attributive=True)} төгрөг")

    if mungu > 0:
        parts.append(f"{number_to_words(mungu, attributive=True)} мөнгө")

    return " ".join(parts)
