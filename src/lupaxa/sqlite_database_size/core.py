"""Rough SQLite database and table size estimates."""

from __future__ import annotations

import os
import sqlite3
from collections.abc import Sequence

from humanize import naturalsize


def format_table(headers: Sequence[str], rows: Sequence[Sequence[object]]) -> str:
    """Render a simple fixed-width text table."""
    str_rows = [[str(cell) for cell in row] for row in rows]
    widths = [len(header) for header in headers]
    for row in str_rows:
        for index, cell in enumerate(row):
            widths[index] = max(widths[index], len(cell))
    lines = [
        "  ".join(header.ljust(widths[index]) for index, header in enumerate(headers)),
        "  ".join("-" * width for width in widths),
    ]
    for row in str_rows:
        lines.append("  ".join(cell.ljust(widths[index]) for index, cell in enumerate(row)))
    return "\n".join(lines)


class DatabaseSizeCalculator:
    """Estimate per-table size by dividing database file bytes evenly."""

    def __init__(self, database: str) -> None:
        self.database = database

    def _connect(self) -> tuple[sqlite3.Connection, sqlite3.Cursor]:
        connection = sqlite3.connect(self.database)
        return connection, connection.cursor()

    def _get_tables(self, cursor: sqlite3.Cursor) -> list[str]:
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'")
        return [row[0] for row in cursor.fetchall()]

    def _quote_identifier(self, name: str) -> str:
        return '"' + name.replace('"', '""') + '"'

    def calculate(self) -> tuple[str, str]:
        """Return rendered table text and a formatted total-size string."""
        connection, cursor = self._connect()
        try:
            tables = self._get_tables(cursor)
            file_size = os.path.getsize(self.database)
            table_count = len(tables) or 1
            per_table_size = file_size // table_count

            rows: list[list[object]] = []
            total_size = 0
            for table in tables:
                cursor.execute(f"SELECT COUNT(*) FROM {self._quote_identifier(table)}")
                row_count = cursor.fetchone()[0]
                cursor.execute(f"PRAGMA table_info({self._quote_identifier(table)})")
                avg_row_length = sum(len(col[2]) for col in cursor.fetchall())
                table_size = per_table_size
                total_size += table_size
                rows.append(
                    [
                        table,
                        row_count,
                        naturalsize(avg_row_length, binary=True),
                        naturalsize(table_size, binary=True),
                    ]
                )
            table_text = format_table(["Table", "Rows", "Avg Row Length", "Table Size"], rows)
            return table_text, naturalsize(total_size if tables else file_size, binary=True)
        finally:
            cursor.close()
            connection.close()

    def format_report(self) -> str:
        """Return the full size report."""
        table_text, total_size = self.calculate()
        return f"{table_text}\n\nTotal Size: {total_size}\n"
