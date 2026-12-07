# Changelog

All notable changes to `mnkit` are documented in this file.

## [0.2.0] - 2026-12-07

### Added
- `mnkit.dates` module: `format_mongolian_date` (`numeric` and `words` styles), `month_name`, and `weekday_name` (`standard` and `numeric` styles).
- `mnkit.suffix` module: 4-way vowel harmony group detector (`detect_harmony_group`) and regular-stem case-suffix helpers (`attach_ablative`, `attach_instrumental`, `attach_comitative`, `attach_dative`).
- CLI subcommands `mnkit date` and `mnkit suffix`.
- Automated PyPI Trusted Publishing GitHub Actions workflow (`.github/workflows/publish.yml`).

## [0.1.0] - 2026-12-07

### Added
- Initial release with MNS 5217:2012 transliteration (`cyrillic_to_latin`, `latin_to_cyrillic`), Mongolian number & MNT currency words (`number_to_words`, `mnt_to_words`), text normalization & vowel harmony detection (`normalize_mongolian`, `detect_vowel_harmony`, `is_cyrillic_mongolian`), CLI, unit tests, and GitHub Actions CI.
