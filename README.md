# FastAPI + Vue Auth Boilerplate

Full-stack authentication boilerplate with:

- FastAPI backend (`server/`)
- Vue 3 + Vue Router frontend (`client/`)
- JWT access + refresh tokens
- Token revocation + refresh rotation
- Basic rate limiting
- SQLite for local development

## Project Structure

```text
web/
  server/   # FastAPI API
  client/   # Vue frontend
```

## Requirements

- Python 3.12+
- [`uv`](https://docs.astral.sh/uv/)
- Node.js + pnpm

## Quick Start

### 1) Start backend

```bash
cd server
uv sync
uv run python setup_db.py
uv run uvicorn app.main:app --reload
```

Backend runs at `http://127.0.0.1:8000` and docs at `http://127.0.0.1:8000/docs`.

### 2) Start frontend

```bash
cd client
pn install
pn dev
```

Frontend runs at `http://127.0.0.1:5173`.

## App Routes (Frontend)

- `/register`
- `/login`
- `/` (home, protected)

## API Routes (Backend)

- `GET /`
- `GET /health`
- `POST /register`
- `POST /token`
- `POST /refresh`
- `POST /logout`
- `GET /users/me`
- `GET /protected`

## Notes

- Set a strong `SECRET_KEY` in `server/app/core/config.py` (or move to env vars) before production use.
- Local SQLite DB files are ignored by git via `server/.gitignore`.
