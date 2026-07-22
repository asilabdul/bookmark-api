# Bookmark API

Personal link locker with tags, search, and an optional API key.

## Run

```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Endpoints

- `GET /health`
- `GET /bookmarks?q=&tag=&limit=&offset=`
- `POST /bookmarks`
- `PUT /bookmarks/{id}`
- `DELETE /bookmarks/{id}`

Set `BOOKMARK_API_KEY` to require `X-API-Key` on writes.
