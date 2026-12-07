"""MNS 5217:2012 Mongolian Cyrillic <-> Latin transliteration."""

from __future__ import annotations

_CYRILLIC_LOWER = {
    "а": "a",
    "б": "b",
    "в": "v",
    "г": "g",
    "д": "d",
    "е": "ye",
    "ё": "yo",
    "ж": "j",
    "з": "z",
    "и": "i",
    "й": "i",
    "к": "k",
    "л": "l",
    "м": "m",
    "н": "n",
    "о": "o",
    "ө": "ö",
    "п": "p",
    "р": "r",
    "с": "s",
    "т": "t",
    "у": "u",
    "ү": "ü",
    "ф": "f",
    "х": "kh",
    "ц": "ts",
    "ч": "ch",
    "ш": "sh",
    "щ": "sh",
    "ъ": "",
    "ы": "y",
    "ь": "i",
    "э": "e",
    "ю": "yu",
    "я": "ya",
}

_CYRILLIC_UPPER_CHARS = frozenset(ch.upper() for ch in _CYRILLIC_LOWER)
_CYRILLIC_LOWER_CHARS = frozenset(_CYRILLIC_LOWER)

_LATIN_MULTI = (
    ("shch", "щ"),
    ("kh", "х"),
    ("ts", "ц"),
    ("ch", "ч"),
    ("sh", "ш"),
    ("ye", "е"),
    ("yo", "ё"),
    ("yu", "ю"),
    ("ya", "я"),
    ("oe", "ө"),
    ("ue", "ү"),
)

_LATIN_SINGLE = {
    "a": "а",
    "b": "б",
    "c": "ц",
    "d": "д",
    "e": "э",
    "f": "ф",
    "g": "г",
    "h": "х",
    "i": "и",
    "j": "ж",
    "k": "к",
    "l": "л",
    "m": "м",
    "n": "н",
    "o": "о",
    "ö": "ө",
    "p": "п",
    "q": "к",
    "r": "р",
    "s": "с",
    "t": "т",
    "u": "у",
    "ü": "ү",
    "v": "в",
    "w": "в",
    "x": "кс",
    "y": "й",
    "z": "з",
}


def _should_upper_digraph(text: str, index: int) -> bool:
    """Return True when an uppercase letter sits in an all-caps context."""
    prev_ch = text[index - 1] if index > 0 else ""
    next_ch = text[index + 1] if index + 1 < len(text) else ""
    next_is_upper = next_ch in _CYRILLIC_UPPER_CHARS
    prev_is_upper = prev_ch in _CYRILLIC_UPPER_CHARS
    next_is_lower = next_ch in _CYRILLIC_LOWER_CHARS
    return next_is_upper or (prev_is_upper and not next_is_lower)


def cyrillic_to_latin(text: str, *, ascii_only: bool = False) -> str:
    """Convert Mongolian Cyrillic text to Latin script per MNS 5217:2012.

    Args:
        text: Input text containing Mongolian Cyrillic characters.
        ascii_only: When True, replace ``ö``/``ü`` with plain ASCII ``o``/``u``.

    Returns:
        Transliterated Latin string.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a str")

    out: list[str] = []
    for idx, ch in enumerate(text):
        lower = ch.lower()
        if lower not in _CYRILLIC_LOWER:
            out.append(ch)
            continue

        mapped = _CYRILLIC_LOWER[lower]
        if ascii_only:
            mapped = mapped.replace("ö", "o").replace("ü", "u")

        if ch.isupper() and mapped:
            if len(mapped) == 1 or _should_upper_digraph(text, idx):
                mapped = mapped.upper()
            else:
                mapped = mapped.capitalize()
        out.append(mapped)

    return "".join(out)


def _is_latin_upper(ch: str) -> bool:
    return ch.isalpha() and ch.isupper() and ch.lower() in _LATIN_SINGLE


def _is_latin_lower(ch: str) -> bool:
    return ch.isalpha() and ch.islower() and ch.lower() in _LATIN_SINGLE


def latin_to_cyrillic(text: str) -> str:
    """Convert Latin-transliterated Mongolian text back to Cyrillic.

    Uses greedy longest-match rules and preserves ALL CAPS, Title Case, and
    lowercase casing.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a str")

    out: list[str] = []
    lower_text = text.lower()
    i = 0
    length = len(text)

    while i < length:
        matched = False
        for src, dst in _LATIN_MULTI:
            end = i + len(src)
            if lower_text.startswith(src, i):
                chunk = text[i:end]
                if chunk.isupper():
                    out.append(dst.upper())
                elif chunk[0].isupper():
                    out.append(dst.capitalize())
                else:
                    out.append(dst)
                i = end
                matched = True
                break

        if matched:
            continue

        ch = text[i]
        lower_ch = ch.lower()
        if lower_ch in _LATIN_SINGLE:
            dst = _LATIN_SINGLE[lower_ch]
            if ch.isupper():
                if len(dst) == 1:
                    out.append(dst.upper())
                else:
                    prev_ch = text[i - 1] if i > 0 else ""
                    next_ch = text[i + 1] if i + 1 < length else ""
                    if _is_latin_upper(next_ch) or (
                        _is_latin_upper(prev_ch) and not _is_latin_lower(next_ch)
                    ):
                        out.append(dst.upper())
                    else:
                        out.append(dst.capitalize())
            else:
                out.append(dst)
        else:
            out.append(ch)
        i += 1

    return "".join(out)
