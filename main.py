#!/usr/bin/env python3
"""Print and validate the reproducible Shorts formula in FORMULA.md."""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parent
FORMULA_PATH = ROOT / "FORMULA.md"

CHECKS = (
    ("hook section", "## 2. LOCK 1 HOOK"),
    ("captions section", "## 3. LOCK 2 CAPTIONS"),
    ("retention section", "## 4. LOCK 3 RETENTION"),
    ("toolchain section", "## 5. TOOLCHAIN"),
    ("applied example section", "## 6. APPLIED BEAT BY BEAT"),
    ("applied example times", "06:00", "02:00", "03:30", "05:00"),
    ("series carry-over section", "## 7. SERIES CARRY-OVER"),
)


def load_formula() -> str:
    try:
        return FORMULA_PATH.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"FAIL: cannot read {FORMULA_PATH.name}: {exc}", file=sys.stderr)
        raise SystemExit(1) from exc


def check(formula: str) -> int:
    failed = False
    for item in CHECKS:
        label, *needles = item
        passed = all(needle in formula for needle in needles)
        print(f"{'PASS' if passed else 'FAIL'}: {label}")
        failed |= not passed
    return 1 if failed else 0


def beats(formula: str) -> str:
    start_marker = "## 6. APPLIED BEAT BY BEAT"
    end_marker = "## 7. SERIES CARRY-OVER"
    start = formula.find(start_marker)
    if start < 0:
        raise ValueError("applied beat-by-beat section not found")
    end = formula.find(end_marker, start)
    return formula[start:] if end < 0 else formula[start:end].rstrip() + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--check", action="store_true", help="check required formula sections")
    group.add_argument("--beats", action="store_true", help="print only the applied beat table section")
    args = parser.parse_args(argv)

    formula = load_formula()
    if args.check:
        return check(formula)
    if args.beats:
        try:
            sys.stdout.write(beats(formula))
        except ValueError as exc:
            print(f"FAIL: {exc}", file=sys.stderr)
            return 1
        return 0

    sys.stdout.write(formula)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        destination = Path(output_dir) / "entry.txt"
        try:
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(formula, encoding="utf-8")
        except OSError as exc:
            print(f"Cannot write {destination}: {exc}", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
