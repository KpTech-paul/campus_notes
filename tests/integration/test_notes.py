import pytest
from app import db
from app.models import Note
pytestmark = pytest.mark.integration
def test_home_page_loads(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"Knowledge" in response.data
def test_create_note_persists_in_database(client, app):
    response = client.post("/notes/new", data={"title":"Operating Systems","subject":"Computer Science","content":"Processes and threads"}, follow_redirects=True)
    assert response.status_code == 200
    assert b"Note created successfully" in response.data
    with app.app_context():
        note = db.session.query(Note).filter_by(title="Operating Systems").first()
        assert note is not None and note.subject == "Computer Science"
def test_edit_note_updates_database(client, app):
    with app.app_context():
        note = Note(title="Old title", subject="General", content="Old content")
        db.session.add(note); db.session.commit(); note_id = note.id
    response = client.post(f"/notes/{note_id}/edit", data={"title":"New title","subject":"Networking","content":"Updated content"}, follow_redirects=True)
    assert response.status_code == 200
    with app.app_context():
        updated = db.session.get(Note, note_id)
        assert updated.title == "New title" and updated.subject == "Networking"
def test_delete_note_removes_database_record(client, app):
    with app.app_context():
        note = Note(title="Delete me", subject="General", content="Temporary")
        db.session.add(note); db.session.commit(); note_id = note.id
    response = client.post(f"/notes/{note_id}/delete", follow_redirects=True)
    assert response.status_code == 200
    with app.app_context():
        assert db.session.get(Note, note_id) is None
def test_search_finds_matching_note(client, app):
    with app.app_context():
        db.session.add(Note(title="Networking", subject="IT", content="IP addressing")); db.session.commit()
    response = client.get("/?q=Networking")
    assert response.status_code == 200 and b"Networking" in response.data
