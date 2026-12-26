import os
import sqlite3
from contextlib import contextmanager
from pathlib import Path
from uuid import uuid4
from datetime import datetime, timezone

@contextmanager
def connection():
    path = Path(os.getenv("ZIGANORYX_DB", "data/studio.sqlite3"))
    path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(path, timeout=10)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys=ON")
    db.execute("PRAGMA busy_timeout=10000")
    try:
        db.execute("CREATE TABLE IF NOT EXISTS projects (id TEXT PRIMARY KEY, name TEXT NOT NULL, description TEXT NOT NULL, created_at TEXT NOT NULL)")
        yield db
        db.commit()
    except Exception:
        db.rollback()
        raise
    finally:
        db.close()

def list_projects():
    with connection() as db:
        return [dict(row) for row in db.execute("SELECT * FROM projects ORDER BY created_at DESC")]

def create_project(name, description):
    project = dict(id=str(uuid4()), name=name, description=description, created_at=datetime.now(timezone.utc).isoformat())
    with connection() as db:
        db.execute("INSERT INTO projects VALUES (:id,:name,:description,:created_at)", project)
    return project

def delete_project(project_id):
    with connection() as db:
        db.execute("BEGIN IMMEDIATE")
        if db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='media_projects'").fetchone():
            db.execute("DELETE FROM media_projects WHERE project_id=?", (project_id,))
        return db.execute("DELETE FROM projects WHERE id=?", (project_id,)).rowcount == 1
