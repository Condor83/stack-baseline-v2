from __future__ import annotations

import sqlite3

from packages.cli.db import get_db_path, init_db, iter_tables


def test_database_tables_exist(tmp_path=None) -> None:
    init_db()
    db_path = get_db_path()
    assert db_path.exists()

    with sqlite3.connect(db_path) as conn:
        cursor = conn.cursor()
        for table_name in iter_tables():
            cursor.execute(
                "SELECT name FROM sqlite_master WHERE type='table' AND name=?",
                (table_name,),
            )
            row = cursor.fetchone()
            assert row is not None, f"Expected table '{table_name}' to exist"
