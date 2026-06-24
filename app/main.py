from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db import SessionLocal, init_db
from app.models import Bookmark
from app.schemas import BookmarkIn, BookmarkOut

app = FastAPI(title='Bookmark API')

@app.on_event('startup')
def startup():
    init_db()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get('/health')
def health():
    return {'ok': True}

@app.post('/bookmarks', response_model=BookmarkOut)
def create_bookmark(payload: BookmarkIn, db: Session = Depends(get_db)):
    row = Bookmark(url=str(payload.url), title=payload.title)
    db.add(row)
    db.commit()
    db.refresh(row)
    return row
