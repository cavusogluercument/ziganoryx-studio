from database import connection
from uuid import uuid4
from datetime import datetime, timezone

def init(db):
    db.execute("CREATE TABLE IF NOT EXISTS media_projects (media_id TEXT PRIMARY KEY, project_id TEXT NOT NULL)")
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
        return [dict(r) for r in db.execute("SELECT m.id,m.name,m.mime,m.created_at,length(m.content) AS size,p.id AS project_id,p.name AS project_name FROM media m LEFT JOIN media_projects l ON l.media_id=m.id LEFT JOIN projects p ON p.id=l.project_id ORDER BY m.created_at DESC")]

def get_media(media_id):
    with connection() as db:
        init(db)
        row = db.execute("SELECT * FROM media WHERE id=?", (media_id,)).fetchone()
        return dict(row) if row else None

def delete_media(media_id):
    with connection() as db:
        init(db)
        db.execute("DELETE FROM media_projects WHERE media_id=?", (media_id,))
        return db.execute("DELETE FROM media WHERE id=?", (media_id,)).rowcount == 1


def assign_project(media_id, project_id):
    with connection() as db:
        init(db)
        db.execute("BEGIN IMMEDIATE") if not db.in_transaction else None
        if not db.execute("SELECT 1 FROM media WHERE id=?", (media_id,)).fetchone():
            return False
        if project_id is not None and not db.execute("SELECT 1 FROM projects WHERE id=?", (project_id,)).fetchone():
            return False
        db.execute("DELETE FROM media_projects WHERE media_id=?", (media_id,))
        if project_id is not None:
            db.execute("INSERT INTO media_projects VALUES (?,?)", (media_id, project_id))
        return True
