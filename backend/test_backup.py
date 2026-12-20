from backup import backup, verify
from database import create_project, delete_project
from media import save_media, assign_project, list_media
import sqlite3

def test_backup_roundtrip(tmp_path, monkeypatch):
    source = tmp_path / "studio.sqlite3"
    monkeypatch.setenv("ZIGANORYX_DB", str(source))
    project = create_project("Backup test", "")
    copy = backup(source, tmp_path / "backups")
    assert verify(copy)
    with sqlite3.connect(copy) as db:
        assert db.execute("SELECT name FROM projects WHERE id=?", (project["id"],)).fetchone() == ("Backup test",)

def test_project_deletion_preserves_media(tmp_path, monkeypatch):
    monkeypatch.setenv("ZIGANORYX_DB", str(tmp_path / "studio.sqlite3"))
    project = create_project("Test", "")
    media = save_media("Test", "image/png", b"fixture")
    assert assign_project(media["id"], project["id"])
    assert delete_project(project["id"])
    assert list_media()[0]["project_id"] is None
    with sqlite3.connect(tmp_path / "studio.sqlite3") as db:
        assert db.execute("SELECT count(*) FROM media_projects").fetchone()[0] == 0
