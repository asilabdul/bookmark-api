from app.models import Bookmark
from app.schemas import BookmarkOut

def to_out(row: Bookmark) -> BookmarkOut:
    tags = [t for t in (row.tags or '').split(',') if t]
    return BookmarkOut(
        id=row.id, url=row.url, title=row.title, tags=tags,
        notes=row.notes or '', favorite=bool(row.favorite),
        collection=getattr(row, 'collection', 'inbox') or 'inbox',
        created_at=row.created_at,
    )
