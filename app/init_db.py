import time
from sqlalchemy import text
from app import create_app, db
app = create_app()
with app.app_context():
    for attempt in range(30):
        try:
            db.session.execute(text("SELECT 1"))
            db.create_all()
            print("Database ready; tables created.")
            break
        except Exception:
            db.session.rollback()
            if attempt == 29:
                raise
            print("Waiting for MySQL...")
            time.sleep(2)
