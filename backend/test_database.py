from database import create_project, list_projects, delete_project

def test_project_lifecycle(tmp_path, monkeypatch):
    monkeypatch.setenv("ZIGANORYX_DB", str(tmp_path / "test.sqlite3"))
    assert list_projects() == []
    project = create_project("Demo", "Description")
    assert list_projects() == [project]
    assert delete_project(project["id"])
    assert not delete_project(project["id"])
    assert list_projects() == []
