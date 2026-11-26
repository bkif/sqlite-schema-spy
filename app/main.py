"""FastAPI routes for SQLite Schema Spy."""

from __future__ import annotations

import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.inspector import SchemaInspector

inspector = SchemaInspector(os.environ.get("SPY_DB_PATH", ":memory:"))
app = FastAPI(title="SQLite Schema Spy")


class QueryRequest(BaseModel):
    sql: str


@app.get("/tables")
def get_tables():
    return {"tables": inspector.list_tables()}


@app.post("/query")
def post_query(req: QueryRequest):
    try:
        return {"rows": inspector.run_select(req.sql)}
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
