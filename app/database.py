import sqlite3

from flask import current_app, g


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(current_app.config["DATABASE"])
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


def close_db(error=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    schema = """
CREATE TABLE IF NOT EXISTS screening_audit (
    respondent_id TEXT PRIMARY KEY,
    created_at TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ', 'now')),
    category TEXT NOT NULL CHECK (category IN ('rendah', 'sedang', 'tinggi'))
);
CREATE TABLE IF NOT EXISTS counselor_priority (
    respondent_id TEXT PRIMARY KEY REFERENCES screening_audit(respondent_id) ON DELETE CASCADE,
    high_probability REAL NOT NULL CHECK (high_probability BETWEEN 0 AND 1)
);
"""
    get_db().executescript(schema)


def save_screening(respondent_id, prediction):
    db = get_db()
    with db:
        db.execute(
            "INSERT INTO screening_audit (respondent_id, category) VALUES (?, ?)",
            (respondent_id, prediction["category"]),
        )
        if prediction["category"] == "tinggi":
            db.execute(
                "INSERT INTO counselor_priority (respondent_id, high_probability) VALUES (?, ?)",
                (respondent_id, prediction["probabilities"]["tinggi"]),
            )


def priority_rows():
    return (
        get_db()
        .execute(
            "SELECT a.respondent_id, a.created_at, p.high_probability "
            "FROM counselor_priority p JOIN screening_audit a USING (respondent_id) "
            "ORDER BY p.high_probability DESC, a.created_at, a.respondent_id"
        )
        .fetchall()
    )


def class_counts():
    return {
        row["category"]: row["total"]
        for row in get_db().execute(
            "SELECT category, COUNT(*) AS total FROM screening_audit GROUP BY category"
        )
    }
