from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import SessionLocal
from app.models import Bookmark
from app.schemas import BookmarkIn, BookmarkOut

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

@router.get('/{bookmark_id}', response_model=BookmarkOut)
def get_bookmark(bookmark_id: int, db: Session = Depends(get_db)):
    row = db.get(Bookmark, bookmark_id)
    if not row:
        raise HTTPException(404, 'not found')
    return row

@router.post('', response_model=BookmarkOut, status_code=201)
def create_bookmark(payload: BookmarkIn, db: Session = Depends(get_db)):
    row = Bookmark(url=str(payload.url), title=payload.title)
    db.add(row)
    db.commit()
    db.refresh(row)
    return row

@router.put('/{bookmark_id}', response_model=BookmarkOut)
def update_bookmark(bookmark_id: int, payload: BookmarkIn, db: Session = Depends(get_db)):
    row = db.get(Bookmark, bookmark_id)
    if not row:
        raise HTTPException(404, 'not found')
    row.url = str(payload.url)
    row.title = payload.title
    db.commit()
    db.refresh(row)
    return row

@router.delete('/{bookmark_id}', status_code=204)
def delete_bookmark(bookmark_id: int, db: Session = Depends(get_db)):
    row = db.get(Bookmark, bookmark_id)
    if not row:
        raise HTTPException(404, 'not found')
    db.delete(row)
    db.commit()
