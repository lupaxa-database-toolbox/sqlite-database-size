"""Command-line interface for sqlite-database-size."""

from __future__ import annotations

import argparse
import sqlite3
import sys

from lupaxa.sqlite_database_size.core import DatabaseSizeCalculator


def parse_arguments(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Estimate SQLite database table sizes.")
    parser.add_argument("--database", required=True, help="Path to the SQLite database file")
    parser.add_argument("--output", help="Output filename (optional; prints to the screen when omitted)")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> None:
    args = parse_arguments(argv)
    calculator = DatabaseSizeCalculator(database=args.database)
    try:
        report = calculator.format_report()
    except sqlite3.Error as err:
        print(f"Error: {err}", file=sys.stderr)
        raise SystemExit(1) from err
    if args.output:
        with open(args.output, "w", encoding="utf-8") as outfile:
            outfile.write(report)
    else:
        print(report, end="")


if __name__ == "__main__":
    main()
