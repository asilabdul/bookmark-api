from app.models import Bookmark
from app.schemas import BookmarkOut

def to_out(row: Bookmark) -> BookmarkOut:
    tags = [t for t in row.tags.split(',') if t] if row.tags else []
    return BookmarkOut(
        id=row.id, url=row.url, title=row.title, tags=tags,
        notes=row.notes or '', favorite=bool(row.favorite), created_at=row.created_at,
    )
