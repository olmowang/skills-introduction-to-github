#!/usr/bin/env python3
import argparse
import csv
import math
import sys


def gap_value(value):
    try:
        number = float(value)
    except ValueError:
        raise argparse.ArgumentTypeError("must be a number")
    if not math.isfinite(number) or number < 0:
        raise argparse.ArgumentTypeError("must be finite and non-negative")
    return number


def main():
    parser = argparse.ArgumentParser(description="Check a tab-separated cue file.")
    parser.add_argument("file", help="TSV file with start, end, text columns")
    parser.add_argument("--gap", type=gap_value, default=1.5,
                        help="report gaps larger than this many seconds (default: 1.5)")
    args = parser.parse_args()
    issues = 0

    def report(message):
        nonlocal issues
        issues += 1
        print(f"{args.file}: {message}", file=sys.stderr)

    try:
        with open(args.file, encoding="utf-8", newline="") as stream:
            rows = csv.reader(stream, delimiter="\t")
            header = next(rows, None)
            if header != ["start", "end", "text"]:
                report("expected header: start<TAB>end<TAB>text")
                return 1

            cues = []
            for row_number, row in enumerate(rows, start=2):
                if len(row) != 3:
                    report(f"row {row_number}: expected 3 tab-separated fields")
                    continue
                try:
                    start, end = float(row[0]), float(row[1])
                except ValueError:
                    report(f"row {row_number}: start and end must be numbers")
                    continue
                if not math.isfinite(start) or not math.isfinite(end):
                    report(f"row {row_number}: NaN and infinity are not valid times")
                    continue
                if start < 0 or end <= start:
                    report(f"row {row_number}: invalid range {start}–{end}")
                    continue
                cues.append((start, end, row_number))

    except (OSError, UnicodeError, csv.Error) as error:
        report(f"cannot read file: {error}")
        return 1

    cues.sort(key=lambda cue: cue[0])
    active = []
    covered_until = None
    covered_row = None

    for start, end, row_number in cues:
        active = [cue for cue in active if cue[1] > start]
        for _, other_end, other_row in active:
            report(f"rows {other_row} and {row_number}: overlapping cues")
        active.append((start, end, row_number))

        if covered_until is not None and start - covered_until > args.gap:
            report(f"gap of {start - covered_until:.3f}s after row {covered_row}")
        if covered_until is None or end > covered_until:
            covered_until, covered_row = end, row_number

    return 1 if issues else 0


if __name__ == "__main__":
    sys.exit(main())
