from fastapi import FastAPI
from app.db import init_db
from app.routers import bookmarks
from app.routers.bookmarks import get_db  # noqa: F401

app = FastAPI(title='Bookmark API')
app.include_router(bookmarks.router)

@app.on_event('startup')
def startup():
    init_db()

@app.get('/health')
def health():
    return {'ok': True}
