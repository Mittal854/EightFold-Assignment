import sqlite3, json, time, os

DB_PATH = os.path.join(os.path.dirname(__file__), "sessions.db")

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
    CREATE TABLE IF NOT EXISTS sessions (
        session_id TEXT PRIMARY KEY,
        user_name TEXT,
        role TEXT,
        level TEXT,
        num_questions INTEGER,
        created_at REAL,
        data TEXT
    )""")
    conn.commit()
    conn.close()

def save_session(session_id, data):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
    INSERT OR REPLACE INTO sessions(session_id, user_name, role, level, num_questions, created_at, data)
    VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        session_id,
        data["user_name"],
        data["role"],
        data["level"],
        data["num_questions"],
        data["created_at"],
        json.dumps(data)
    ))
    conn.commit()
    conn.close()

def load_session(session_id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT data FROM sessions WHERE session_id=?", (session_id,))
    row = c.fetchone()
    conn.close()
    if not row:
        return None
    return json.loads(row[0])
