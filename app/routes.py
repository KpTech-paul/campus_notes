from flask import Blueprint, render_template, request, redirect, url_for, flash
from sqlalchemy import or_
from app import db
from app.models import Note
from app.validators import validate_note
notes_bp = Blueprint("notes", __name__)

@notes_bp.get("/")
def index():
    query = request.args.get("q", "").strip()
    statement = Note.query
    if query:
        statement = statement.filter(or_(Note.title.ilike(f"%{query}%"), Note.content.ilike(f"%{query}%"), Note.subject.ilike(f"%{query}%")))
    return render_template("index.html", notes=statement.order_by(Note.created_at.desc()).all(), query=query)

@notes_bp.route("/notes/new", methods=["GET", "POST"])
def create_note():
    if request.method == "POST":
        title, subject, content = request.form.get("title", ""), request.form.get("subject", "").strip() or "General", request.form.get("content", "")
        valid, error = validate_note(title, content)
        if not valid:
            flash(error, "error")
            return render_template("note_form.html", note=None), 400
        db.session.add(Note(title=title.strip(), subject=subject, content=content.strip()))
        db.session.commit()
        flash("Note created successfully.", "success")
        return redirect(url_for("notes.index"))
    return render_template("note_form.html", note=None)

@notes_bp.route("/notes/<int:note_id>/edit", methods=["GET", "POST"])
def edit_note(note_id):
    note = db.get_or_404(Note, note_id)
    if request.method == "POST":
        title, content = request.form.get("title", ""), request.form.get("content", "")
        valid, error = validate_note(title, content)
        if not valid:
            flash(error, "error")
            return render_template("note_form.html", note=note), 400
        note.title, note.subject, note.content = title.strip(), request.form.get("subject", "").strip() or "General", content.strip()
        db.session.commit()
        flash("Note updated successfully.", "success")
        return redirect(url_for("notes.index"))
    return render_template("note_form.html", note=note)

@notes_bp.post("/notes/<int:note_id>/delete")
def delete_note(note_id):
    note = db.get_or_404(Note, note_id)
    db.session.delete(note)
    db.session.commit()
    flash("Note deleted.", "success")
    return redirect(url_for("notes.index"))
