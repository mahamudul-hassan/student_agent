import sqlite3
import json
from database.db_setup import get_connection
 
# ══════════════════════════════════════════════════════════════════
#  USER helpers
# ══════════════════════════════════════════════════════════════════
 
def create_user(username, hashed_password):
    conn = get_connection()
    try:
        conn.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, hashed_password)
        )
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False  # username already exists
    finally:
        conn.close()
 
def get_user_by_username(username):
    conn = get_connection()
    row = conn.execute(
        "SELECT * FROM users WHERE username = ?", (username,)
    ).fetchone()
    conn.close()
    return dict(row) if row else None
 
def get_user_by_id(user_id):
    conn = get_connection()
    row = conn.execute(
        "SELECT * FROM users WHERE id = ?", (user_id,)
    ).fetchone()
    conn.close()
    return dict(row) if row else None
 
# ══════════════════════════════════════════════════════════════════
#  CHAT helpers
# ══════════════════════════════════════════════════════════════════
 
def create_chat(user_id, chapter_id, title="নতুন চ্যাট"):
    conn = get_connection()
    cur = conn.execute(
        "INSERT INTO chats (user_id, chapter_id, title) VALUES (?, ?, ?)",
        (user_id, chapter_id, title)
    )
    chat_id = cur.lastrowid
    conn.commit()
    conn.close()
    return chat_id
 
def get_chats_by_chapter(user_id, chapter_id):
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM chats WHERE user_id=? AND chapter_id=? ORDER BY created_at DESC",
        (user_id, chapter_id)
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]
 
def update_chat_title(chat_id, title):
    conn = get_connection()
    conn.execute("UPDATE chats SET title=? WHERE id=?", (title, chat_id))
    conn.commit()
    conn.close()
 
def delete_chat(chat_id):
    conn = get_connection()
    conn.execute("DELETE FROM messages WHERE chat_id=?", (chat_id,))
    conn.execute("DELETE FROM chats WHERE id=?", (chat_id,))
    conn.commit()
    conn.close()
 
# ══════════════════════════════════════════════════════════════════
#  MESSAGE helpers
# ══════════════════════════════════════════════════════════════════
 
def add_message(chat_id, role, content, source_type="ai"):
    conn = get_connection()
    conn.execute(
        "INSERT INTO messages (chat_id, role, content, source_type) VALUES (?, ?, ?, ?)",
        (chat_id, role, content, source_type)
    )
    conn.commit()
    conn.close()
 
def get_messages(chat_id):
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM messages WHERE chat_id=? ORDER BY created_at ASC",
        (chat_id,)
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]
 
# ══════════════════════════════════════════════════════════════════
#  NOTE helpers
# ══════════════════════════════════════════════════════════════════
 
def save_note(user_id, chat_id, chapter_id, title, content):
    conn = get_connection()
    cur = conn.execute(
        "INSERT INTO notes (user_id, chat_id, chapter_id, title, content) VALUES (?, ?, ?, ?, ?)",
        (user_id, chat_id, chapter_id, title, content)
    )
    note_id = cur.lastrowid
    conn.commit()
    conn.close()
    return note_id
 
def get_notes_by_user(user_id):
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM notes WHERE user_id=? ORDER BY created_at DESC",
        (user_id,)
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]
 
def get_notes_by_chapter(user_id, chapter_id):
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM notes WHERE user_id=? AND chapter_id=? ORDER BY created_at DESC",
        (user_id, chapter_id)
    ).fetchall()
    conn.close()
    return [dict(r) for r in rows]
 
def delete_note(note_id):
    conn = get_connection()
    conn.execute("DELETE FROM notes WHERE id=?", (note_id,))
    conn.commit()
    conn.close()
 
# ══════════════════════════════════════════════════════════════════
#  EXAM INSTANCE helpers
# ══════════════════════════════════════════════════════════════════
 
def create_exam_instance(exam_type, chapter_id, questions, time_seconds):
    """
    questions: list of dicts — stored as JSON string.
    Once created, this record is NEVER modified (immutable design).
    """
    conn = get_connection()
    cur = conn.execute(
        "INSERT INTO exam_instances (exam_type, chapter_id, questions, time_seconds) VALUES (?, ?, ?, ?)",
        (exam_type, chapter_id, json.dumps(questions, ensure_ascii=False), time_seconds)
    )
    instance_id = cur.lastrowid
    conn.commit()
    conn.close()
    return instance_id
 
def get_exam_instance(instance_id):
    conn = get_connection()
    row = conn.execute(
        "SELECT * FROM exam_instances WHERE id=?", (instance_id,)
    ).fetchone()
    conn.close()
    if row:
        d = dict(row)
        d["questions"] = json.loads(d["questions"])
        return d
    return None
 
def get_exam_instances_by_user(user_id):
    """Get all exam instances a user has attempted."""
    conn = get_connection()
    rows = conn.execute("""
        SELECT DISTINCT ei.* FROM exam_instances ei
        JOIN exam_attempts ea ON ea.exam_instance_id = ei.id
        WHERE ea.user_id = ?
        ORDER BY ei.created_at DESC
    """, (user_id,)).fetchall()
    conn.close()
    results = []
    for r in rows:
        d = dict(r)
        d["questions"] = json.loads(d["questions"])
        results.append(d)
    return results
 
# ══════════════════════════════════════════════════════════════════
#  EXAM ATTEMPT helpers
# ══════════════════════════════════════════════════════════════════
 
def create_attempt(user_id, exam_instance_id):
    conn = get_connection()
    cur = conn.execute(
        "INSERT INTO exam_attempts (user_id, exam_instance_id) VALUES (?, ?)",
        (user_id, exam_instance_id)
    )
    attempt_id = cur.lastrowid
    conn.commit()
    conn.close()
    return attempt_id
 
def save_attempt_answers(attempt_id, answers_dict):
    conn = get_connection()
    conn.execute(
        "UPDATE exam_attempts SET answers=? WHERE id=?",
        (json.dumps(answers_dict, ensure_ascii=False), attempt_id)
    )
    conn.commit()
    conn.close()
 
def complete_attempt(attempt_id, score, feedback):
    conn = get_connection()
    conn.execute("""
        UPDATE exam_attempts
        SET completed=1, score=?, feedback=?, completed_at=datetime('now')
        WHERE id=?
    """, (score, feedback, attempt_id))
    conn.commit()
    conn.close()
 
def get_attempt(attempt_id):
    conn = get_connection()
    row = conn.execute(
        "SELECT * FROM exam_attempts WHERE id=?", (attempt_id,)
    ).fetchone()
    conn.close()
    if row:
        d = dict(row)
        d["answers"] = json.loads(d["answers"] or "{}")
        return d
    return None
 
def get_user_attempts(user_id):
    conn = get_connection()
    rows = conn.execute("""
        SELECT ea.*, ei.exam_type, ei.time_seconds
        FROM exam_attempts ea
        JOIN exam_instances ei ON ei.id = ea.exam_instance_id
        WHERE ea.user_id = ?
        ORDER BY ea.started_at DESC
    """, (user_id,)).fetchall()
    conn.close()
    results = []
    for r in rows:
        d = dict(r)
        d["answers"] = json.loads(d["answers"] or "{}")
        results.append(d)
    return results