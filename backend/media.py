from database import connection
from uuid import uuid4
from datetime import datetime, timezone

def init(db):
    db.execute("CREATE TABLE IF NOT EXISTS media (id TEXT PRIMARY KEY, name TEXT NOT NULL, mime TEXT NOT NULL, created_at TEXT NOT NULL, content BLOB NOT NULL)")

def save_media(name, mime, content):
    item = dict(id=str(uuid4()), name=name, mime=mime, created_at=datetime.now(timezone.utc).isoformat())
    with connection() as db:
        init(db)
        db.execute("INSERT INTO media VALUES (:id,:name,:mime,:created_at,:content)", {**item, "content": content})
    return item

def list_media():
    with connection() as db:
        init(db)
        return [dict(r) for r in db.execute("SELECT id,name,mime,created_at,length(content) AS size FROM media ORDER BY created_at DESC")]

def get_media(media_id):
    with connection() as db:
        init(db)
        row = db.execute("SELECT * FROM media WHERE id=?", (media_id,)).fetchone()
        return dict(row) if row else None

def delete_media(media_id):
    with connection() as db:
        init(db)
        return db.execute("DELETE FROM media WHERE id=?", (media_id,)).rowcount == 1
