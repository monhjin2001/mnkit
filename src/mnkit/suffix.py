"""Mongolian 4-way vowel harmony and regular-stem case-suffix attachment."""

from __future__ import annotations

import unicodedata

_LEGACY_MAP = str.maketrans({
    "Є": "Ө",
    "є": "ө",
    "Ї": "Ү",
    "ї": "ү",
    "º": "ө",
    "¿": "ү",
})

_HARMONY_A = frozenset("ауя")
_HARMONY_O = frozenset("оё")
_HARMONY_OE = frozenset("ө")
_HARMONY_E = frozenset("эүе")

_MONGOLIAN_VOWELS = frozenset("аэоөуүияёюе")
_DIPHTHONG_ENDINGS = ("ай", "эй", "ой", "уй", "үй")

_ABLATIVE_SUFFIX = {"а": "аас", "э": "ээс", "о": "оос", "ө": "өөс"}
_INSTRUMENTAL_SUFFIX = {"а": "аар", "э": "ээр", "о": "оор", "ө": "өөр"}
_COMITATIVE_SUFFIX = {"а": "тай", "о": "той", "э": "тэй", "ө": "тэй"}

_DATIVE_D_ENDINGS = frozenset("йьлмн")
_DATIVE_T_ENDINGS = frozenset("грв")
_DATIVE_ID_ENDINGS = frozenset("жчшщ")


def _validate_word(word: str) -> str:
    if not isinstance(word, str):
        raise TypeError("word must be a str")
    stripped = word.strip()
    if not stripped:
        raise ValueError("word must not be empty")
    return stripped


def _normalize_stem(word: str) -> str:
    return unicodedata.normalize("NFC", word).translate(_LEGACY_MAP).lower()


def detect_harmony_group(word: str) -> str:
    """Detect the 4-way Mongolian vowel harmony group (``а``, ``о``, ``ө``, ``э``).

    Words containing only neutral vowels (``и``, ``й``, ``ы``) default to ``"э"``.
    """
    cleaned = _validate_word(word)
    stem = _normalize_stem(cleaned)
    for ch in stem:
        if ch in _HARMONY_A:
            return "а"
        if ch in _HARMONY_O:
            return "о"
        if ch in _HARMONY_OE:
            return "ө"
        if ch in _HARMONY_E:
            return "э"
    return "э"


def _needs_buffer_g(stem_lower: str) -> bool:
    """Return True if a stem takes a buffer ``г`` before vowel-initial suffixes."""
    return stem_lower[-1] in _MONGOLIAN_VOWELS or stem_lower.endswith(_DIPHTHONG_ENDINGS)


def _apply_case(word: str, suffix: str) -> str:
    has_alpha = any(ch.isalpha() for ch in word)
    if has_alpha and word.isupper():
        return word + suffix.upper()
    return word + suffix


def attach_ablative(word: str) -> str:
    """Attach the Mongolian ablative case suffix (``-аас/-ээс/-оос/-өөс``)."""
    cleaned = _validate_word(word)
    stem = _normalize_stem(cleaned)
    group = detect_harmony_group(cleaned)
    suffix = _ABLATIVE_SUFFIX[group]
    if _needs_buffer_g(stem):
        suffix = "г" + suffix
    return _apply_case(cleaned, suffix)


def attach_instrumental(word: str) -> str:
    """Attach the Mongolian instrumental case suffix (``-аар/-ээр/-оор/-өөр``)."""
    cleaned = _validate_word(word)
    stem = _normalize_stem(cleaned)
    group = detect_harmony_group(cleaned)
    suffix = _INSTRUMENTAL_SUFFIX[group]
    if _needs_buffer_g(stem):
        suffix = "г" + suffix
    return _apply_case(cleaned, suffix)


def attach_comitative(word: str) -> str:
    """Attach the Mongolian comitative case suffix (``-тай/-тэй/-той``)."""
    cleaned = _validate_word(word)
    group = detect_harmony_group(cleaned)
    return _apply_case(cleaned, _COMITATIVE_SUFFIX[group])


def attach_dative(word: str) -> str:
    """Attach the Mongolian dative-locative case suffix (``-д/-т/-ид/-ад...``).

    Designed for regular stems; irregular stems with fleeting ``н`` or special
    historical forms are outside scope.
    """
    cleaned = _validate_word(word)
    stem = _normalize_stem(cleaned)
    last = stem[-1]

    if last in _MONGOLIAN_VOWELS or last in _DATIVE_D_ENDINGS:
        suffix = "д"
    elif last in _DATIVE_T_ENDINGS and len(stem) >= 2 and stem[-2] in _MONGOLIAN_VOWELS:
        suffix = "т"
    elif last in _DATIVE_ID_ENDINGS:
        suffix = "ид"
    else:
        suffix = detect_harmony_group(cleaned) + "д"

    return _apply_case(cleaned, suffix)
