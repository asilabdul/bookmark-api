from app.db import SessionLocal, init_db
from app.models import Bookmark

SAMPLES = [
    ('https://fastapi.tiangolo.com', 'FastAPI', 'python,docs'),
    ('https://sqlalchemy.org', 'SQLAlchemy', 'python,db'),
]

def main():
    init_db()
    db = SessionLocal()
    for url, title, tags in SAMPLES:
        if not db.query(Bookmark).filter_by(url=url).first():
            db.add(Bookmark(url=url, title=title, tags=tags))
    db.commit()

if __name__ == '__main__':
    main()
