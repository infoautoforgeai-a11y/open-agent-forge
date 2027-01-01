"""Minimal MCP task server. Install the optional `mcp` package to run it."""
from __future__ import annotations
import os
import sqlite3
from pathlib import Path

DB_PATH = Path(os.environ.get("TASK_DB_PATH", "tasks.sqlite3"))

def connect():
    db = sqlite3.connect(DB_PATH)
    db.execute("CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY, title TEXT NOT NULL, done INTEGER NOT NULL DEFAULT 0)")
    return db

def add_task(title: str) -> dict:
    title = title.strip()
    if not title or len(title) > 200:
        raise ValueError("title must contain 1–200 characters")
    with connect() as db:
        cur = db.execute("INSERT INTO tasks(title) VALUES (?)", (title,))
        return {"id": cur.lastrowid, "title": title, "done": False}

def list_tasks() -> list[dict]:
    with connect() as db:
        rows = db.execute("SELECT id, title, done FROM tasks ORDER BY id").fetchall()
    return [{"id": i, "title": t, "done": bool(d)} for i, t, d in rows]

def complete_task(task_id: int) -> dict:
    with connect() as db:
        cur = db.execute("UPDATE tasks SET done=1 WHERE id=?", (int(task_id),))
        if cur.rowcount != 1:
            raise ValueError("task not found")
        row = db.execute("SELECT id, title, done FROM tasks WHERE id=?", (int(task_id),)).fetchone()
    return {"id": row[0], "title": row[1], "done": bool(row[2])}

try:
    from mcp.server.fastmcp import FastMCP
except ImportError:
    FastMCP = None

if FastMCP is not None:
    mcp = FastMCP("portfolio-task-tracker")
    mcp.tool()(add_task)
    mcp.tool()(list_tasks)
    mcp.tool()(complete_task)

if __name__ == "__main__":
    if FastMCP is None:
        raise SystemExit("Install the optional dependency first: pip install 'mcp>=1.0,<2'")
    # Bind behind your hosting platform's HTTPS reverse proxy; never expose without auth.
    mcp.run(transport="streamable-http")
