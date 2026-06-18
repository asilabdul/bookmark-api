from fastapi import FastAPI

app = FastAPI(title='Bookmark API')

@app.get('/health')
def health():
    return {'ok': True, 'service': 'bookmark-api'}
