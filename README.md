# Quick Note Application (Flask)

A one-page note app with a Python backend that saves notes in a SQLite database. Built with Flask, SQLite, and the browser `fetch()` API, with server-side validation and automated tests. Built as an internship skill task.

## Objectives covered

| Objective | Where |
|-----------|-------|
| Python project with Flask and SQLite | `app.py`, `requirements.txt` |
| `notes` table (id, text, created_at) | `init_db()` in `app.py` |
| API routes: save a note, list all notes as JSON | `POST /notes`, `GET /notes` in `app.py` |
| One HTML page with a text box and Save button, using `fetch()` | `templates/index.html` |
| Notes shown on the same page, newest first, no reload | `ORDER BY id DESC` + `renderNote()` in `index.html` |
| Empty notes refused on the server, not only in the browser | `add_note()` returns HTTP 400 |
| Automated tests | `test_app.py` |

## Project structure

```
quick-note-app/
├── app.py               # Flask app, SQLite setup, API routes
├── templates/
│   └── index.html       # One-page UI (HTML + CSS + JS)
├── test_app.py          # Unit tests for the API
├── requirements.txt
├── .gitignore
└── README.md
```

## Run it

Requires Python 3.8+.

```
pip install -r requirements.txt
python app.py
```

- App: http://127.0.0.1:5000
- Notes API: http://127.0.0.1:5000/notes
- The SQLite file `notes.db` is created automatically on first run.

Optional virtual environment:

```
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
```

Run tests:

```
python -m unittest test_app.py -v
```

## Endpoints

| Method | URL | Description |
|--------|-----|-------------|
| POST | `/notes` | Save a new note. Returns `201` with the saved note |
| GET | `/notes` | List all notes as JSON, newest first |
| GET | `/` | The one-page note app |

### Request body (POST /notes)

```json
{ "text": "Buy milk on the way home" }
```

### Response (201)

```json
{
  "id": 1,
  "text": "Buy milk on the way home",
  "created_at": "2026-12-19T07:30:00.000000+00:00"
}
```

**Validation rules:** `text` is required, must be a string, and must not be empty or only spaces. Leading and trailing spaces are trimmed before saving.

## Error responses

| Status | When |
|--------|------|
| 400 Bad Request | Note is missing, not a string, empty, or only whitespace |

Example (400):

```json
{ "error": "Note cannot be empty." }
```

## Try it with curl

```
curl -X POST http://127.0.0.1:5000/notes \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello"}'

curl http://127.0.0.1:5000/notes
```

## Screenshots

![Quick Note app](screenshots/app.png)

## Tech stack

Python, Flask, SQLite, HTML, CSS, JavaScript (`fetch`)
