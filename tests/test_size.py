"""DatabaseSizeCalculator behaviour tests."""

from __future__ import annotations

import os
import sqlite3

from lupaxa.sqlite_database_size.core import DatabaseSizeCalculator


def test_size_report_lists_tables(tmp_path) -> None:
    database = tmp_path / "sized.db"
    connection = sqlite3.connect(database)
    connection.execute("CREATE TABLE inventory (sku TEXT PRIMARY KEY)")
    connection.execute("INSERT INTO inventory (sku) VALUES ('A1')")
    connection.commit()
    connection.close()

    report = DatabaseSizeCalculator(str(database)).format_report()

    assert "inventory" in report
    assert "Total Size:" in report
    assert os.path.getsize(database) > 0
