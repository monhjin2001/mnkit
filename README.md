# mnkit — Mongolian Text & Number Toolkit

[![CI](https://github.com/monhjin2001/mnkit/actions/workflows/ci.yml/badge.svg)](https://github.com/monhjin2001/mnkit/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A lightweight, zero-dependency Python library and CLI for Mongolian Cyrillic text processing, MNS 5217:2012 transliteration, Mongolian number-to-words & MNT currency formatting, date/weekday formatting, case-suffix attachment, homoglyph/legacy encoding normalization, and vowel harmony detection.

Монгол кирилл бичвэрийг боловсруулах, MNS 5217:2012 стандартаар Латин ↔ Кирилл хөрвүүлэх, тоо болон төгрөгийн дүнг монгол үсгээр бичих, эвдэрсэн кодчилол/ижил үсэг засах, эгшиг зохицол тодорхойлох зориулалттай, нэмэлт сангаас хамааралгүй Python багц ба CLI хэрэгсэл.

## Features / Боломжууд

- **Transliteration (`cyrillic_to_latin`, `latin_to_cyrillic`):** Implements MNS 5217:2012 Cyrillic-to-Latin romanization with optional `ascii_only=True` (`ö`→`o`, `ü`→`u`), smart digraph casing (`ХӨВСГӨЛ` → `KHÖVSGÖL`, `Хөвсгөл` → `Khövsgöl`), and greedy Latin-to-Cyrillic conversion.
- **Number & Currency Words (`number_to_words`, `mnt_to_words`):** Converts integers up to trillions (`их наяд`) into grammatically accurate Mongolian words (standalone & attributive forms) and formats MNT (`төгрөг`, `мөнгө`) amounts.
- **Text Normalization (`normalize_mongolian`, `detect_vowel_harmony`, `is_cyrillic_mongolian`):** Fixes mixed Latin homoglyphs inside Cyrillic words without corrupting pure English words, repairs legacy Arial Mon / broken CP1251 characters (`Є/є` → `Ө/ө`, `Ї/ї` → `Ү/ү`), normalizes whitespace, and detects Mongolian vowel harmony (`masculine`, `feminine`, `neutral`).
- **Date & Weekday Formatting (`format_mongolian_date`, `month_name`, `weekday_name`):** Formats dates in numeric (`2026 оны 12 дугаар сарын 7`) or full-words Mongolian styles and resolves month/weekday names.
- **Case Suffixes (`detect_harmony_group`, `attach_ablative`, `attach_instrumental`, `attach_comitative`, `attach_dative`):** 4-way vowel harmony detection and regular-stem case-suffix attachment (`-аас/-ээс/-оос/-өөс`, `-аар/-ээр/-оор/-өөр`, `-тай/-тэй/-той`, `-д/-т/-ид/-ад...`). *(Note: regular-stem rules; irregular stems with fleeting `н` or historical mutations are outside scope.)*
- **Zero Dependencies & CLI:** Uses only the Python standard library (`>=3.9`).

## Installation / Суулгах

```bash
git clone https://github.com/monhjin2001/mnkit.git
cd mnkit
pip install -e .
```

## Python API Usage

```python
from mnkit import (
    cyrillic_to_latin,
    latin_to_cyrillic,
    number_to_words,
    mnt_to_words,
    normalize_mongolian,
    detect_vowel_harmony,
    is_cyrillic_mongolian,
    format_mongolian_date,
    month_name,
    weekday_name,
    detect_harmony_group,
    attach_ablative,
    attach_instrumental,
    attach_comitative,
    attach_dative,
)

# 1. Transliteration (MNS 5217:2012)
print(cyrillic_to_latin("Хөвсгөл"))                # Khövsgöl
print(cyrillic_to_latin("Хөвсгөл", ascii_only=True))  # Khovsgol
print(cyrillic_to_latin("ХӨВСГӨЛ"))                # KHÖVSGÖL
print(latin_to_cyrillic("Ulaanbaatar"))            # Улаанбаатар

# 2. Numbers & MNT currency
print(number_to_words(2026))                       # хоёр мянга хорин зургаа
print(number_to_words(1234567))                    # нэг сая хоёр зуун гучин дөрвөн мянга таван зуун жаран долоо
print(mnt_to_words(5000))                          # таван мянган төгрөг
print(mnt_to_words(100.50))                        # нэг зуун төгрөг тавин мөнгө

# 3. Normalization & Vowel Harmony
print(normalize_mongolian("Python Mонгол Єдєр"))   # Python Монгол Өдөр
print(detect_vowel_harmony("Монгол"))              # masculine
print(detect_vowel_harmony("Өглөө"))               # feminine
print(detect_vowel_harmony("Бичиг"))               # neutral
print(is_cyrillic_mongolian("Сайн уу"))            # True

# 4. Dates & Case Suffixes
print(format_mongolian_date("2026-12-07"))                  # 2026 оны 12 дугаар сарын 7
print(format_mongolian_date("2026-12-07", style="words"))   # хоёр мянга хорин зургаан оны арван хоёрдугаар сарын долоо
print(weekday_name("2026-12-07"))                           # Даваа
print(attach_ablative("Хөвсгөл"))                           # Хөвсгөлөөс
print(attach_comitative("Монгол"))                          # Монголтой
print(attach_dative("Улаанбаатар"))                         # Улаанбаатарт
```

## CLI Usage

```bash
mnkit translit "Хөвсгөл"
mnkit translit "Хөвсгөл" --ascii
mnkit translit "Khövsgöl" --to cyrillic
mnkit number 2026
mnkit number 100.50 --mnt
mnkit normalize "Python   Mонгол   Єдєр"
mnkit harmony "Монгол"
mnkit date 2026-12-07
mnkit date 2026-12-07 --style words
mnkit date 2026-12-07 --weekday
mnkit suffix "Хөвсгөл" --case ablative
mnkit suffix "Монгол" --case comitative
mnkit suffix "Улаанбаатар" --case dative
```

## Running Tests / Тест ажиллуулах

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

On Windows PowerShell:

```powershell
$env:PYTHONPATH = "src"; python -m unittest discover -s tests -v
```

## Contributing / Хувь нэмэр оруулах

Contributions, bug reports, and pull requests are welcome! Please open an issue or submit a pull request on GitHub with unit tests covering any new behavior.

## License

This project is licensed under the [MIT License](LICENSE).
