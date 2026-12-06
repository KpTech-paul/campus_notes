import pytest
from app.validators import validate_note
def test_valid_note_is_accepted():
    assert validate_note("Database Systems", "Lecture notes") == (True, None)
@pytest.mark.parametrize("title,content", [("", "Some content"), ("   ", "Some content"), ("Valid title", ""), ("Valid title", "   ")])
def test_missing_title_or_content_is_rejected(title, content):
    valid, error = validate_note(title, content)
    assert valid is False and error is not None
def test_title_over_150_characters_is_rejected():
    valid, error = validate_note("x" * 151, "Content")
    assert valid is False
    assert error == "Title must be 150 characters or fewer."
