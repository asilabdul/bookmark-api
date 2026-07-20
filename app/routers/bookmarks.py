from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.auth import require_key
from app.db import SessionLocal
from app.models import Bookmark
from app.schemas import BookmarkIn, BookmarkOut
from app.serialize import to_out
from app.search import search_bookmarks
from app.paging import page_slice

router = APIRouter(prefix='/bookmarks', tags=['bookmarks'])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def pack(payload: BookmarkIn) -> dict:
    return {'url': str(payload.url), 'title': payload.title, 'tags': ','.join(payload.tags), 'notes': payload.notes, 'favorite': payload.favorite}

@router.get('', response_model=list[BookmarkOut])
def list_bookmarks(tag: str | None = None, q: str | None = None, limit: int = 20, offset: int = 0, db: Session = Depends(get_db)):
    rows = search_bookmarks(db, q) if q else db.query(Bookmark).order_by(Bookmark.id.desc()).all()
    out = [to_out(r) for r in rows]
    if tag:
        out = [b for b in out if tag in b.tags]
    return page_slice(out, limit, offset)

@router.get('/{bookmark_id}', response_model=BookmarkOut)
def get_bookmark(bookmark_id: int, db: Session = Depends(get_db)):
    row = db.get(Bookmark, bookmark_id)
    if not row:
        raise HTTPException(404, 'not found')
    return to_out(row)

@router.post('', response_model=BookmarkOut, status_code=201, dependencies=[Depends(require_key)])
def create_bookmark(payload: BookmarkIn, db: Session = Depends(get_db)):
    row = Bookmark(**pack(payload))
    db.add(row)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, 'url already saved')
    db.refresh(row)
    return to_out(row)

@router.put('/{bookmark_id}', response_model=BookmarkOut, dependencies=[Depends(require_key)])
def update_bookmark(bookmark_id: int, payload: BookmarkIn, db: Session = Depends(get_db)):
    row = db.get(Bookmark, bookmark_id)
    if not row:
        raise HTTPException(404, 'not found')
    for key, value in pack(payload).items():
        setattr(row, key, value)
    row.updated_at = datetime.utcnow()
    db.commit()
    db.refresh(row)
    return to_out(row)

@router.delete('/{bookmark_id}', status_code=204, dependencies=[Depends(require_key)])
def delete_bookmark(bookmark_id: int, db: Session = Depends(get_db)):
    row = db.get(Bookmark, bookmark_id)
    if not row:
        raise HTTPException(404, 'not found')
    db.delete(row)
    db.commit()
