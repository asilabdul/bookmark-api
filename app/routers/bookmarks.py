from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db import SessionLocal
from app.models import Bookmark
from app.schemas import BookmarkOut

router = APIRouter(prefix='/bookmarks', tags=['bookmarks'])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('', response_model=list[BookmarkOut])
def list_bookmarks(db: Session = Depends(get_db)):
    return db.query(Bookmark).order_by(Bookmark.id.desc()).all()
