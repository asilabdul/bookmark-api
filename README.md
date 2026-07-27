# Bookmark API

Personal link locker with tags, search, and an optional API key.

## Run

```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Writes are open unless `BOOKMARK_API_KEY` is set. Then send `X-API-Key`.

`GET /export.json` dumps the whole library.
