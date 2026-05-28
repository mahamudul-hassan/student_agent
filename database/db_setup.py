import sqlite3
import os
 
DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data", "physics_first_paper.db")
 
def get_connection():
    """Return a SQLite connection to the database."""
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn
 
def initialize_database():
    """Create all tables if they don't exist. Also runs safe migrations."""
    conn = get_connection()
    cur  = conn.cursor()
 
    # ── Users ────────────────────────────────────────────────────────────────
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            username   TEXT    UNIQUE NOT NULL,
            password   TEXT    NOT NULL,
            created_at TEXT    DEFAULT (datetime('now'))
        )
    """)
 
    # ── Chats ────────────────────────────────────────────────────────────────
    cur.execute("""
        CREATE TABLE IF NOT EXISTS chats (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id    INTEGER NOT NULL,
            chapter_id INTEGER NOT NULL,
            title      TEXT    NOT NULL DEFAULT 'নতুন চ্যাট',
            created_at TEXT    DEFAULT (datetime('now')),
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)
 
    # ── Messages ─────────────────────────────────────────────────────────────
    cur.execute("""
        CREATE TABLE IF NOT EXISTS messages (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            chat_id     INTEGER NOT NULL,
            role        TEXT    NOT NULL CHECK(role IN ('user','assistant')),
            content     TEXT    NOT NULL,
            source_type TEXT    DEFAULT 'ai',
            created_at  TEXT    DEFAULT (datetime('now')),
            FOREIGN KEY (chat_id) REFERENCES chats(id)
        )
    """)
 
    # ── Notes ────────────────────────────────────────────────────────────────
    cur.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id         INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id    INTEGER NOT NULL,
            chat_id    INTEGER,
            chapter_id INTEGER,
            title      TEXT    NOT NULL,
            content    TEXT    NOT NULL,
            created_at TEXT    DEFAULT (datetime('now')),
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)
 
    # ── Exam Instances (immutable once created) ───────────────────────────────
    cur.execute("""
        CREATE TABLE IF NOT EXISTS exam_instances (
            id           INTEGER PRIMARY KEY AUTOINCREMENT,
            exam_type    TEXT    NOT NULL,
            difficulty   TEXT    NOT NULL DEFAULT 'normal',
            chapter_id   INTEGER,
            questions    TEXT    NOT NULL,
            time_seconds INTEGER NOT NULL,
            created_at   TEXT    DEFAULT (datetime('now'))
        )
    """)
 
    # ── Safe migration: add 'difficulty' column if upgrading from old DB ──────
    existing_cols = [row[1] for row in cur.execute("PRAGMA table_info(exam_instances)")]
    if "difficulty" not in existing_cols:
        cur.execute("ALTER TABLE exam_instances ADD COLUMN difficulty TEXT NOT NULL DEFAULT 'normal'")
 
    # ── Exam Attempts ─────────────────────────────────────────────────────────
    cur.execute("""
        CREATE TABLE IF NOT EXISTS exam_attempts (
            id               INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id          INTEGER NOT NULL,
            exam_instance_id INTEGER NOT NULL,
            answers          TEXT    DEFAULT '{}',
            score            REAL,
            feedback         TEXT,
            completed        INTEGER DEFAULT 0,
            started_at       TEXT    DEFAULT (datetime('now')),
            completed_at     TEXT,
            FOREIGN KEY (user_id)          REFERENCES users(id),
            FOREIGN KEY (exam_instance_id) REFERENCES exam_instances(id)
        )
    """)
 
    # ── Knowledge Sources (future RAG) ────────────────────────────────────────
    cur.execute("""
        CREATE TABLE IF NOT EXISTS knowledge_sources (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            file_name   TEXT    UNIQUE NOT NULL,
            source_type TEXT    NOT NULL,
            chunk_count INTEGER DEFAULT 0,
            indexed     INTEGER DEFAULT 0,
            added_at    TEXT    DEFAULT (datetime('now'))
        )
    """)
 
    conn.commit()
    conn.close()