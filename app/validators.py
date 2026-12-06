def validate_note(title, content):
    if not title or not title.strip():
        return False, "Title is required."
    if len(title.strip()) > 150:
        return False, "Title must be 150 characters or fewer."
    if not content or not content.strip():
        return False, "Content is required."
    return True, None
