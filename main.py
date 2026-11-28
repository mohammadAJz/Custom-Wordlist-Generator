#!/usr/bin/env python3
"""
Custom Wordlist Generator - v3.0
Author: MJ
---------------------------------
Author: MJ

DISCLAIMER:
This tool is intended only for authorized penetration testing with
written permission from the owner of the target system or account.
Unauthorized use against systems or accounts belonging to others is
illegal. The user is solely responsible for its use.
"""

import argparse
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime
from itertools import permutations
from pathlib import Path

BANNER = r"""
╔══════════════════════════════════════════╗
║       CUSTOM WORDLIST GENERATOR          ║
║               Version 3.0                ║
╚══════════════════════════════════════════╝
"""

SEPARATORS = ["", "@", "_", "-", "."]
LEET_MAP = {"a": "4", "e": "3", "i": "1", "o": "0", "s": "5"}
COMMON_SUFFIXES = ["", "!", "123", "@123", "#", "1", "12", "01", "007"]
COMMON_PREFIXES = ["", "!", "#"]

MIN_YEAR = 1900
MAX_YEAR = datetime.now().year + 1


def get_user_data():
    print("\n[+] Enter test data")
    print("[+] Leave optional fields blank.\n")

    fields = {
        "first_name": "First Name",
        "last_name": "Last Name",
        "phone": "Phone Number",
        "birth_year": "Birth Year",
        "company": "Company Name",
        "house_number": "House Number",
        "pet_name": "Pet Name",
        "custom": "Custom Keyword",
    }

    data = {}
    for key, label in fields.items():
        value = input(f"[?] {label}: ").strip()
        if value:
            data[key] = value

    return list(data.values())


def validate_inputs(words, min_len, max_len, years):
    errors = []

    words = [w.strip() for w in words if w and w.strip()]
    if len(words) < 2:
        errors.append("At least two non-empty fields are required.")

    if min_len < 1:
        errors.append(f"min-len cannot be less than 1 (received: {min_len}).")

    if max_len < 1:
        errors.append(f"max-len cannot be less than 1 (received: {max_len}).")

    if min_len > max_len:
        errors.append(
            f"min-len ({min_len}) cannot be greater than max-len ({max_len})."
        )

    if years:
        for y in years:
            if not (MIN_YEAR <= y <= MAX_YEAR):
                errors.append(
                    f"Year {y} is invalid (must be between {MIN_YEAR} and {MAX_YEAR})."
                )

    if errors:
        print("\n[-] Invalid input:")
        for err in errors:
            print(f"    - {err}")
        sys.exit(1)

    return words


def leetspeak(word):
    leet = "".join(LEET_MAP.get(ch.lower(), ch) for ch in word)
    return leet if leet != word else None


def case_forms(word):
    """Return uppercase and lowercase forms used to build combinations."""
    forms = {word, word.lower(), word.upper(), word.capitalize()}
    return list(forms)


def single_word_variants(word, min_len, max_len, years):
    """Generate single-word variants using case, leetspeak, and affixes."""
    base_forms = case_forms(word)
    leet = leetspeak(word)
    if leet:
        base_forms.append(leet)

    for form in base_forms:
        if min_len <= len(form) <= max_len:
            yield form
        for affixed in apply_affixes(form, min_len, max_len, years):
            yield affixed


def apply_affixes(word, min_len, max_len, years):
    suffixes = list(COMMON_SUFFIXES)
    if years:
        suffixes += [str(y) for y in years]
        suffixes += [str(y)[-2:] for y in years]

    for prefix in COMMON_PREFIXES:
        for suffix in suffixes:
            if not prefix and not suffix:
                continue
            candidate = f"{prefix}{word}{suffix}"
            if min_len <= len(candidate) <= max_len:
                yield candidate


def combination_variants(words, min_len, max_len, years, full_variants=False):
    """
    Generate two- and three-word combinations in every permutation.
    Case forms are used as building blocks. When full_variants is enabled,
    leetspeak forms are also included, which can greatly increase output size.
    """
    word_forms = []
    for word in words:
        forms = case_forms(word)
        if full_variants:
            leet = leetspeak(word)
            if leet:
                forms.append(leet)
        word_forms.append(forms)

    for size in (2, 3):
        if size > len(words):
            continue
        for idx_group in permutations(range(len(words)), size):
            for forms_combo in _cartesian_forms(idx_group, word_forms):
                for separator in SEPARATORS:
                    joined = separator.join(forms_combo)
                    if min_len <= len(joined) <= max_len:
                        yield joined
                    for affixed in apply_affixes(joined, min_len, max_len, years):
                        yield affixed


def _cartesian_forms(idx_group, word_forms):
    """Generate the Cartesian product of the selected word forms."""
    pools = [word_forms[i] for i in idx_group]
    result = [[]]
    for pool in pools:
        result = [r + [p] for r in result for p in pool]
    for r in result:
        yield r


def generate_variants(words, min_len, max_len, years, full_variants=False):
    """Yield generated variants without storing them in memory."""
    for word in words:
        yield from single_word_variants(word, min_len, max_len, years)
    yield from combination_variants(words, min_len, max_len, years, full_variants)


def save_wordlist(variant_generator, output_path, dedup=True):
    """
    Write generated entries to a temporary file. When dedup is enabled and
    the system sort utility is available, use `sort -u` to sort and remove
    duplicates without keeping the entire wordlist in memory.
    Otherwise, write the raw output or use the in-memory fallback.
    """
    count = 0
    with tempfile.NamedTemporaryFile(
        mode="w", delete=False, encoding="utf-8", suffix=".raw"
    ) as tmp:
        tmp_path = Path(tmp.name)
        for item in variant_generator:
            tmp.write(item + "\n")
            count += 1

    output_path.parent.mkdir(parents=True, exist_ok=True)

    sort_bin = shutil.which("sort")
    if dedup and sort_bin:
        with output_path.open("w", encoding="utf-8") as out_file:
            subprocess.run([sort_bin, "-u", str(tmp_path)], stdout=out_file, check=True)
        final_count = sum(1 for _ in output_path.open(encoding="utf-8"))
    else:
        if dedup:
            print("[!] 'sort' was not found; using in-memory deduplication (this may be slow or memory-intensive).")
            seen = set()
            with output_path.open("w", encoding="utf-8") as out_file, tmp_path.open(encoding="utf-8") as in_file:
                for line in in_file:
                    if line not in seen:
                        seen.add(line)
                        out_file.write(line)
            final_count = len(seen)
        else:
            shutil.move(str(tmp_path), output_path)
            final_count = count

    tmp_path.unlink(missing_ok=True)
    return final_count


def resolve_output_path(output_arg, force):
    output_path = Path(output_arg)
    if output_path.exists() and not force:
        answer = input(
            f"[?] File '{output_path}' already exists and will be overwritten. Continue? [y/N]: "
        ).strip().lower()
        if answer != "y":
            print("[-] Operation cancelled. Use --force to skip this confirmation.")
            sys.exit(0)
    return output_path


def parse_args():
    parser = argparse.ArgumentParser(
        description="Custom Wordlist Generator - for authorized penetration testing"
    )
    parser.add_argument("--words", "-w", nargs="+", help="Base words (non-interactive mode)")
    parser.add_argument("--years", "-y", nargs="+", type=int, help="Relevant years (e.g. 1990 2024)")
    parser.add_argument("--min-len", type=int, default=6, help="Minimum password length (default: 6)")
    parser.add_argument("--max-len", type=int, default=20, help="Maximum password length (default: 20)")
    parser.add_argument("--output", "-o", default="output/wordlist.txt", help="Output file path")
    parser.add_argument("--force", action="store_true", help="Overwrite the output file without confirmation")
    parser.add_argument("--no-dedup", action="store_true", help="Disable duplicate removal")
    parser.add_argument(
        "--full-variants",
        action="store_true",
        help="Include leetspeak in multi-word combinations (greatly increases output size)",
    )
    return parser.parse_args()


def main():
    print(BANNER)
    args = parse_args()

    try:
        raw_words = args.words if args.words else get_user_data()
        words = validate_inputs(raw_words, args.min_len, args.max_len, args.years)

        output_path = resolve_output_path(args.output, args.force)

        print("\n[+] Generating wordlist...")
        variant_gen = generate_variants(
            words,
            min_len=args.min_len,
            max_len=args.max_len,
            years=args.years,
            full_variants=args.full_variants,
        )
        total = save_wordlist(variant_gen, output_path, dedup=not args.no_dedup)

        print("\n[+] Wordlist generated successfully!")
        print(f"[+] Total lines: {total}")
        print(f"[+] Output file: {output_path}")

    except KeyboardInterrupt:
        print("\n[-] Operation cancelled by user.")
        sys.exit(130)
    except PermissionError as e:
        print(f"\n[-] Insufficient permission to write the file: {e}")
        sys.exit(1)
    except FileNotFoundError as e:
        print(f"\n[-] The specified path was not found: {e}")
        sys.exit(1)
    except OSError as e:
        print(f"\n[-] System error while writing the file: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()