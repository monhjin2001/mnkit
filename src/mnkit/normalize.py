"""Mongolian text normalization, homoglyph repair, and vowel harmony helpers."""

from __future__ import annotations

import re
import unicodedata

_LEGACY_MAP = str.maketrans({
    "Є": "Ө",
    "є": "ө",
    "Ї": "Ү",
    "ї": "ү",
    "º": "ө",
    "¿": "ү",
})

_HOMOGLYPH_MAP = str.maketrans({
    "A": "А",
    "a": "а",
    "B": "В",
    "C": "С",
    "c": "с",
    "E": "Е",
    "e": "е",
    "H": "Н",
    "K": "К",
    "k": "к",
    "M": "М",
    "O": "О",
    "o": "о",
    "P": "Р",
    "p": "р",
    "T": "Т",
    "X": "Х",
    "x": "х",
    "y": "у",
})

_CYRILLIC_CHAR_RE = re.compile(r"[А-Яа-яӨөҮүЁё]")
_TOKEN_SPLIT_RE = re.compile(r"(\s+)")
_HORIZONTAL_SPACE_RE = re.compile(r"[ \t]+")

_MASCULINE_VOWELS = frozenset("аоуяё")
_FEMININE_VOWELS = frozenset("эөүе")


def is_cyrillic_mongolian(text: str) -> bool:
    """Return True if ``text`` contains at least one Mongolian Cyrillic letter."""
    if not isinstance(text, str):
        raise TypeError("text must be a str")
    return bool(_CYRILLIC_CHAR_RE.search(text))


def normalize_mongolian(
    text: str,
    *,
    fix_homoglyphs: bool = True,
    fix_legacy: bool = True,
    collapse_spaces: bool = True,
) -> str:
    """Normalize Mongolian Cyrillic text.

    Applies Unicode NFC normalization and optionally repairs legacy Arial Mon /
    broken CP1251 characters, mixed Latin homoglyphs inside Cyrillic tokens
    (leaving pure English words untouched), and extra horizontal whitespace.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a str")

    result = unicodedata.normalize("NFC", text)

    if fix_legacy:
        result = result.translate(_LEGACY_MAP)

    if fix_homoglyphs:
        tokens = _TOKEN_SPLIT_RE.split(result)
        fixed_tokens = [
            tok.translate(_HOMOGLYPH_MAP) if _CYRILLIC_CHAR_RE.search(tok) else tok
            for tok in tokens
        ]
        result = "".join(fixed_tokens)

    if collapse_spaces:
        lines = result.splitlines()
        cleaned_lines = [
            _HORIZONTAL_SPACE_RE.sub(" ", line).strip(" \t") for line in lines
        ]
        trailing_newline = "\n" if result.endswith("\n") else ""
        result = "\n".join(cleaned_lines) + trailing_newline

    return result


def detect_vowel_harmony(word: str) -> str:
    """Detect Mongolian vowel harmony class for a word.

    Returns:
        ``"masculine"`` (эр үг), ``"feminine"`` (эм үг), or ``"neutral"`` (саармаг).
    """
    if not isinstance(word, str):
        raise TypeError("word must be a str")

    normalized = unicodedata.normalize("NFC", word).translate(_LEGACY_MAP).lower()
    for ch in normalized:
        if ch in _MASCULINE_VOWELS:
            return "masculine"
        if ch in _FEMININE_VOWELS:
            return "feminine"
    return "neutral"
