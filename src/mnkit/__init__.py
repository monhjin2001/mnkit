"""mnkit — Lightweight Mongolian text, transliteration, and number-to-words toolkit."""

from mnkit.dates import format_mongolian_date, month_name, weekday_name
from mnkit.normalize import (
    detect_vowel_harmony,
    is_cyrillic_mongolian,
    normalize_mongolian,
)
from mnkit.numbers import mnt_to_words, number_to_words
from mnkit.suffix import (
    attach_ablative,
    attach_comitative,
    attach_dative,
    attach_instrumental,
    detect_harmony_group,
)
from mnkit.translit import cyrillic_to_latin, latin_to_cyrillic

__version__ = "0.2.0"

__all__ = [
    "__version__",
    "cyrillic_to_latin",
    "latin_to_cyrillic",
    "number_to_words",
    "mnt_to_words",
    "normalize_mongolian",
    "detect_vowel_harmony",
    "is_cyrillic_mongolian",
    "format_mongolian_date",
    "month_name",
    "weekday_name",
    "detect_harmony_group",
    "attach_ablative",
    "attach_instrumental",
    "attach_comitative",
    "attach_dative",
]
