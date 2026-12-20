from database import connection
from datetime import datetime, timezone
from uuid import uuid4

def init(db):
    db.execute("CREATE TABLE IF NOT EXISTS generation_history (id TEXT PRIMARY KEY, engine TEXT NOT NULL, kind TEXT NOT NULL, status TEXT NOT NULL, created_at TEXT NOT NULL, duration_ms INTEGER NOT NULL)")

def record(engine, kind, status, duration_ms):
    with connection() as db:
        init(db)
        db.execute("INSERT INTO generation_history VALUES (?,?,?,?,?,?)", (str(uuid4()), engine, kind, status, datetime.now(timezone.utc).isoformat(), duration_ms))

def recent():
    with connection() as db:
        init(db)
        return [dict(r) for r in db.execute("SELECT * FROM generation_history ORDER BY created_at DESC LIMIT 100")]
