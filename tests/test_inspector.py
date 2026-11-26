"""Tests for SQLite Schema Spy."""

from fastapi.testclient import TestClient
from app.inspector import SchemaInspector
import app.main as main_mod


def test_tables_and_readonly_query(tmp_path) -> None:
    db_file = tmp_path / "demo.db"
    insp = SchemaInspector(str(db_file))
    insp.conn.execute("CREATE TABLE items (id INTEGER PRIMARY KEY, name TEXT)")
    insp.conn.execute("INSERT INTO items (name) VALUES ('widget')")
    insp.conn.commit()
    main_mod.inspector = insp

    client = TestClient(main_mod.app)
    assert client.get("/tables").json()["tables"] == ["items"]
    assert client.post("/query", json={"sql": "SELECT * FROM items"}).json()["rows"][0]["name"] == "widget"
    assert client.post("/query", json={"sql": "DELETE FROM items"}).status_code == 400
