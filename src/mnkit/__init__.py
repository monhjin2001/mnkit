"""mnkit — Lightweight Mongolian text, transliteration, and number-to-words toolkit."""

from mnkit.normalize import (
    detect_vowel_harmony,
    is_cyrillic_mongolian,
    normalize_mongolian,
)
from mnkit.numbers import mnt_to_words, number_to_words
from mnkit.translit import cyrillic_to_latin, latin_to_cyrillic

__version__ = "0.1.0"

__all__ = [
    "__version__",
    "cyrillic_to_latin",
    "latin_to_cyrillic",
    "number_to_words",
    "mnt_to_words",
    "normalize_mongolian",
    "detect_vowel_harmony",
    "is_cyrillic_mongolian",
]
