import sqlite3
from contextlib import closing
from datetime import datetime, timezone

from flask import Flask, jsonify, render_template, request

app = Flask(__name__)
DB_PATH = "notes.db"


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    with closing(get_db()) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
        conn.commit()


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/notes", methods=["POST"])
def add_note():
    data = request.get_json(silent=True) or {}
    text = data.get("text")

    # Server-side validation: refuse missing, non-string, or empty/whitespace notes
    if not isinstance(text, str) or not text.strip():
        return jsonify({"error": "Note cannot be empty."}), 400

    text = text.strip()
    created_at = datetime.now(timezone.utc).isoformat()

    with closing(get_db()) as conn:
        cur = conn.execute(
            "INSERT INTO notes (text, created_at) VALUES (?, ?)",
            (text, created_at),
        )
        conn.commit()
        note_id = cur.lastrowid

    return jsonify({"id": note_id, "text": text, "created_at": created_at}), 201


@app.route("/notes", methods=["GET"])
def get_notes():
    with closing(get_db()) as conn:
        rows = conn.execute(
            "SELECT id, text, created_at FROM notes ORDER BY id DESC"
        ).fetchall()
    return jsonify([dict(row) for row in rows])


init_db()

if __name__ == "__main__":
    app.run(debug=True)
