"""SQLite schema introspector and read-only query runner."""

from __future__ import annotations

import sqlite3
from typing import Any, Dict, List


class SchemaInspector:
    def __init__(self, db_path: str) -> None:
        self.conn = sqlite3.connect(db_path, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row

    def list_tables(self) -> List[str]:
        rows = self.conn.execute(
            "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"
        ).fetchall()
        return [r["name"] for r in rows]

    def run_select(self, sql: str) -> List[Dict[str, Any]]:
        if not sql.strip().lower().startswith("select"):
            raise ValueError("Only SELECT queries are permitted")
        rows = self.conn.execute(sql).fetchall()
        return [dict(r) for r in rows]
