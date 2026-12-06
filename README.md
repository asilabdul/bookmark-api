# Bookmark API

A FastAPI REST service for saving, tagging, searching, and exporting bookmarks, built with SQLAlchemy, Pydantic validation, pagination, rate limiting, and optional API-key authentication.

![Swagger UI / API Demo](docs/screenshot-placeholder.png)
<!-- Replace with a screenshot of /docs (OpenAPI/Swagger UI) or sample curl output -->

## Features
- CRUD endpoints for bookmarks with tag filtering, sorting, pagination, and full-text search
- Optional `X-API-Key` header protection on write endpoints (`BOOKMARK_API_KEY`)
- Built-in rate limiting, structured error responses, and `GET /export.json`
- Containerized with Docker and covered by `pytest` + `httpx` tests

## Tech Stack
- **Backend:** Python, FastAPI, Uvicorn, SQLAlchemy 2.0, Pydantic v2
- **Testing & Ops:** pytest, httpx, Docker, Makefile

## Run Locally
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env        # optionally set BOOKMARK_API_KEY
uvicorn app.main:app --reload
```
API docs are available at `http://127.0.0.1:8000/docs`. Run tests with `pytest`.

## What I Built & Learned
- Structured a modular FastAPI app separating routers, schemas, models, pagination, sorting, search, and rate limiting.
- Implemented clean API-key middleware and automated endpoint tests using `pytest` and `httpx`.
