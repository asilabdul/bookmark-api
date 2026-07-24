from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app.auth import require_key
from app.routers.bookmarks import get_db
from app.models import Bookmark

router = APIRouter(prefix='/bookmarks', tags=['bookmarks'], dependencies=[Depends(require_key)])

class Ids(BaseModel):
    ids: list[int]

@router.post('/bulk-delete')
def bulk_delete(payload: Ids, db: Session = Depends(get_db)):
    deleted = 0
    for bookmark_id in payload.ids:
        row = db.get(Bookmark, bookmark_id)
        if row:
            db.delete(row)
            deleted += 1
    db.commit()
    return {'deleted': deleted}
