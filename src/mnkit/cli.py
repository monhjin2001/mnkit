"""Command-line interface for mnkit."""

from __future__ import annotations

import argparse
import sys
from typing import Sequence

from mnkit import __version__
from mnkit.normalize import detect_vowel_harmony, normalize_mongolian
from mnkit.numbers import mnt_to_words, number_to_words
from mnkit.translit import cyrillic_to_latin, latin_to_cyrillic


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="mnkit",
        description="Mongolian Cyrillic text, transliteration, and number toolkit",
    )
    parser.add_argument(
        "--version", action="version", version=f"%(prog)s {__version__}"
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    p_translit = subparsers.add_parser(
        "translit", help="Transliterate between Mongolian Cyrillic and Latin"
    )
    p_translit.add_argument("text", help="Input text to convert")
    p_translit.add_argument(
        "--to",
        choices=("latin", "cyrillic"),
        default="latin",
        help="Target script (default: latin)",
    )
    p_translit.add_argument(
        "--ascii",
        action="store_true",
        help="Replace ö/ü with plain ASCII o/u when converting to Latin",
    )

    p_number = subparsers.add_parser(
        "number", help="Convert numbers or MNT currency amounts to Mongolian words"
    )
    p_number.add_argument("value", help="Integer or decimal amount")
    p_number.add_argument(
        "--mnt",
        action="store_true",
        help="Format value as Mongolian Tugrik (төгрөг, мөнгө)",
    )

    p_normalize = subparsers.add_parser(
        "normalize", help="Normalize Mongolian Cyrillic text and fix broken encodings"
    )
    p_normalize.add_argument("text", help="Input text to normalize")

    p_harmony = subparsers.add_parser(
        "harmony", help="Detect Mongolian vowel harmony of a word"
    )
    p_harmony.add_argument("word", help="Word to classify")

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """CLI entry point for mnkit."""
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except (OSError, ValueError):
            pass

    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.command == "translit":
        if args.to == "latin":
            print(cyrillic_to_latin(args.text, ascii_only=args.ascii))
        else:
            print(latin_to_cyrillic(args.text))
        return 0

    if args.command == "number":
        if args.mnt:
            try:
                print(mnt_to_words(args.value))
            except ValueError as exc:
                print(f"Error: {exc}", file=sys.stderr)
                return 2
        else:
            try:
                num = int(args.value)
            except ValueError:
                print(
                    "Error: integer value required unless --mnt is specified",
                    file=sys.stderr,
                )
                return 2
            try:
                print(number_to_words(num))
            except ValueError as exc:
                print(f"Error: {exc}", file=sys.stderr)
                return 2
        return 0

    if args.command == "normalize":
        print(normalize_mongolian(args.text))
        return 0

    if args.command == "harmony":
        print(detect_vowel_harmony(args.word))
        return 0

    parser.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
