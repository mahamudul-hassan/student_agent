import os

BASE_DIR = "./"

structure = {
    "app.py": "",
    "requirements.txt": "streamlit\npython-dotenv\nsqlite3\n",
    ".env": "OPENAI_API_KEY=\n",

    "database/__init__.py": "",
    "database/db_setup.py": """# Creates SQLite tables

import sqlite3

DB_PATH = "data/physics_first_paper.db"

def create_tables():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT UNIQUE,
        password TEXT
    )
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS exams (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        score INTEGER,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    ''')

    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_tables()
""",

    "database/db_helpers.py": """# DB helper functions

import sqlite3

DB_PATH = "data/physics_first_paper.db"

def get_connection():
    return sqlite3.connect(DB_PATH)
""",

    "modules/__init__.py": "",

    "modules/auth.py": """# Signup / Login logic

def signup(username, password):
    return {"status": "success", "user": username}

def login(username, password):
    return {"status": "success", "user": username}
""",

    "modules/chapters.py": """# Chapter list

def get_chapters():
    return [
        "Physical Quantities & Measurement",
        "Motion",
        "Force",
        "Work, Energy & Power"
    ]
""",

    "modules/chat.py": """# AI Chat + RAG placeholder

def chat_response(question):
    return f"Answer (mocked): {question}"
""",

    "modules/notes.py": """# Notes generation

def generate_notes(text):
    return f"Summary Notes:\\n{text[:200]}"
""",

    "modules/exams.py": """# Exam generation + evaluation

def generate_exam(chapter):
    return {
        "chapter": chapter,
        "questions": [
            "What is force?",
            "Define Newton's second law."
        ]
    }

def evaluate_exam(answers):
    return {"score": len(answers) * 5}
""",

    "modules/knowledge_base.py": """# KB scanner (dummy)

import os

KB_PATH = "knowledge_base"

def scan_kb():
    data = []
    for root, dirs, files in os.walk(KB_PATH):
        for f in files:
            data.append(os.path.join(root, f))
    return data
""",

    "pages/__init__.py": "",

    "pages/home.py": """# Home page

import streamlit as st

def show_home():
    st.title("Physics First Paper AI")
""",

    "pages/chapter_page.py": "import streamlit as st\n",
    "pages/chat_page.py": "import streamlit as st\n",
    "pages/notes_page.py": "import streamlit as st\n",
    "pages/exam_page.py": "import streamlit as st\n",
    "pages/result_page.py": "import streamlit as st\n",
    "pages/history_page.py": "import streamlit as st\n",

    "data/physics_first_paper.db": ""
}

folders = [
    "database",
    "modules",
    "pages",
    "knowledge_base/physics_books",
    "knowledge_base/hsc_mcq",
    "knowledge_base/hsc_written",
    "knowledge_base/du_mcq",
    "knowledge_base/du_written",
    "knowledge_base/buet_mcq",
    "knowledge_base/buet_written",
    "data"
]

def create_structure():
    # create folders
    for folder in folders:
        path = os.path.join(BASE_DIR, folder)
        os.makedirs(path, exist_ok=True)

    # create files
    for file_path, content in structure.items():
        full_path = os.path.join(BASE_DIR, file_path)
        os.makedirs(os.path.dirname(full_path), exist_ok=True)

        with open(full_path, "w", encoding="utf-8") as f:
            f.write(content)

    print("✅ Project structure created successfully!")

if __name__ == "__main__":
    create_structure()