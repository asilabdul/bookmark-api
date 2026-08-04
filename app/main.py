from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.db import init_db
from app.routers import bookmarks, bulk, export
from app.errors import install_errors

VERSION = '1.0.0'
app = FastAPI(title='Bookmark API', version=VERSION, description='Save links locally with tags and search.')
app.add_middleware(CORSMiddleware, allow_origins=['http://localhost:3000'], allow_methods=['*'], allow_headers=['*'])
install_errors(app)
app.include_router(bookmarks.router)
app.include_router(bulk.router)
app.include_router(export.router)

@app.on_event('startup')
def startup():
    init_db()

@app.get('/health')
def health():
    return {'ok': True, 'version': VERSION}
