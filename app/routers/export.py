from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.routers.bookmarks import get_db
from app.models import Bookmark
from app.serialize import to_out

router = APIRouter(tags=['export'])

@router.get('/export.json')
def export_json(db: Session = Depends(get_db)):
    return [to_out(row).model_dump(mode='json') for row in db.query(Bookmark).all()]
