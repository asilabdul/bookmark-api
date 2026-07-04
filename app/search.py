from sqlalchemy.orm import Session
from app.models import Bookmark

def search_bookmarks(db: Session, q: str):
    like = f'%{q.lower()}%'
    return db.query(Bookmark).filter(
        (Bookmark.title.ilike(like)) | (Bookmark.url.ilike(like)) | (Bookmark.notes.ilike(like))
    ).all()
