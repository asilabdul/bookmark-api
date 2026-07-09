from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.db import init_db
from app.routers import bookmarks

app = FastAPI(title='Bookmark API', version='0.2.0')
app.add_middleware(CORSMiddleware, allow_origins=['http://localhost:3000'], allow_methods=['*'], allow_headers=['*'])
app.include_router(bookmarks.router)

@app.on_event('startup')
def startup():
    init_db()

@app.get('/health')
def health():
    return {'ok': True}
