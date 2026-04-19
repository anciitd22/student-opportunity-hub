import json
import sqlite3
from pathlib import Path

from flask import current_app, g


SCHEMA = """
CREATE TABLE IF NOT EXISTS sources (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    base_url TEXT NOT NULL,
    notes TEXT,
    last_checked TEXT,
    is_priority INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS opportunities (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    slug TEXT NOT NULL UNIQUE,
    opportunity_type TEXT NOT NULL,
    organization TEXT NOT NULL,
    field TEXT NOT NULL,
    level TEXT NOT NULL,
    region TEXT NOT NULL,
    mode TEXT NOT NULL,
    status TEXT NOT NULL,
    summary TEXT NOT NULL,
    eligibility TEXT,
    benefits TEXT,
    application_start TEXT,
    application_end TEXT,
    duration TEXT,
    stipend TEXT,
    location TEXT,
    source_id INTEGER,
    source_url TEXT NOT NULL,
    apply_url TEXT,
    pdf_url TEXT,
    pdf_title TEXT,
    pdf_summary TEXT,
    tags_json TEXT NOT NULL DEFAULT '[]',
    featured INTEGER NOT NULL DEFAULT 0,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(source_id) REFERENCES sources(id)
);
"""


def dict_factory(cursor, row):
    return {column[0]: row[index] for index, column in enumerate(cursor.description)}


def get_db():
    if "db" not in g:
        db = sqlite3.connect(current_app.config["DATABASE"])
        db.row_factory = dict_factory
        g.db = db
    return g.db


def close_db(_error=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def ensure_database(database_path: str | Path):
    database_path = Path(database_path)
    database_path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(database_path)
    try:
        db.executescript(SCHEMA)
        db.commit()
    finally:
        db.close()


def execute(query: str, params: tuple = ()):
    db = get_db()
    cursor = db.execute(query, params)
    db.commit()
    return cursor


def query_all(query: str, params: tuple = ()):
    return get_db().execute(query, params).fetchall()


def query_one(query: str, params: tuple = ()):
    return get_db().execute(query, params).fetchone()


def upsert_source(source: dict):
    existing = query_one("SELECT id FROM sources WHERE base_url = ?", (source["base_url"],))
    payload = (
        source["name"],
        source["category"],
        source["base_url"],
        source.get("notes"),
        source.get("last_checked"),
        int(source.get("is_priority", False)),
    )

    if existing:
        execute(
            """
            UPDATE sources
            SET name = ?, category = ?, notes = ?, last_checked = ?, is_priority = ?
            WHERE id = ?
            """,
            (payload[0], payload[1], payload[3], payload[4], payload[5], existing["id"]),
        )
        return existing["id"]

    cursor = execute(
        """
        INSERT INTO sources (name, category, base_url, notes, last_checked, is_priority)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        payload,
    )
    return cursor.lastrowid


def upsert_opportunity(item: dict):
    source_id = item.get("source_id")
    tags_json = json.dumps(item.get("tags", []))
    payload = (
        item["title"],
        item["slug"],
        item["opportunity_type"],
        item["organization"],
        item["field"],
        item["level"],
        item["region"],
        item["mode"],
        item["status"],
        item["summary"],
        item.get("eligibility"),
        item.get("benefits"),
        item.get("application_start"),
        item.get("application_end"),
        item.get("duration"),
        item.get("stipend"),
        item.get("location"),
        source_id,
        item["source_url"],
        item.get("apply_url"),
        item.get("pdf_url"),
        item.get("pdf_title"),
        item.get("pdf_summary"),
        tags_json,
        int(item.get("featured", False)),
    )

    existing = query_one("SELECT id FROM opportunities WHERE slug = ?", (item["slug"],))
    if existing:
        execute(
            """
            UPDATE opportunities
            SET title = ?, opportunity_type = ?, organization = ?, field = ?, level = ?,
                region = ?, mode = ?, status = ?, summary = ?, eligibility = ?, benefits = ?,
                application_start = ?, application_end = ?, duration = ?, stipend = ?, location = ?,
                source_id = ?, source_url = ?, apply_url = ?, pdf_url = ?, pdf_title = ?,
                pdf_summary = ?, tags_json = ?, featured = ?, updated_at = CURRENT_TIMESTAMP
            WHERE id = ?
            """,
            payload[:1]
            + payload[2:17]
            + (payload[17], payload[18], payload[19], payload[20], payload[21], payload[22], payload[23], payload[24], existing["id"]),
        )
        return existing["id"]

    cursor = execute(
        """
        INSERT INTO opportunities (
            title, slug, opportunity_type, organization, field, level, region, mode, status,
            summary, eligibility, benefits, application_start, application_end, duration,
            stipend, location, source_id, source_url, apply_url, pdf_url, pdf_title, pdf_summary,
            tags_json, featured
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        payload,
    )
    return cursor.lastrowid
