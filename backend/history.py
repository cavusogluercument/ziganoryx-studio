from database import connection
from datetime import datetime, timezone
from uuid import uuid4

def init(db):
    db.execute("CREATE TABLE IF NOT EXISTS generation_history (id TEXT PRIMARY KEY, engine TEXT NOT NULL, kind TEXT NOT NULL, status TEXT NOT NULL, created_at TEXT NOT NULL, duration_ms INTEGER NOT NULL)")
    db.execute("CREATE INDEX IF NOT EXISTS idx_history_created ON generation_history(created_at DESC)")

def record(engine, kind, status, duration_ms):
    with connection() as db:
        init(db)
        db.execute("INSERT INTO generation_history VALUES (?,?,?,?,?,?)", (str(uuid4()), engine, kind, status, datetime.now(timezone.utc).isoformat(), duration_ms))

def recent():
    with connection() as db:
        init(db)
        return [dict(r) for r in db.execute("SELECT * FROM generation_history ORDER BY created_at DESC LIMIT 100")]


def analytics():
    with connection() as db:
        init(db)
        totals = dict(db.execute("SELECT count(*) AS total, coalesce(sum(status='succeeded'),0) AS succeeded, coalesce(sum(status='failed'),0) AS failed, coalesce(avg(duration_ms),0) AS average_ms FROM generation_history").fetchone())
        engines = [dict(r) for r in db.execute("SELECT engine, count(*) AS total, sum(status='succeeded') AS succeeded, avg(duration_ms) AS average_ms FROM generation_history GROUP BY engine ORDER BY total DESC, engine")]
        return {"totals": totals, "engines": engines}
