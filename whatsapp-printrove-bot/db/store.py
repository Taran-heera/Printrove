import os
import json
import sqlite3
import time
from typing import Any, Dict, Optional

DB_PATH = os.getenv("DB_PATH", "db.sqlite3")

def _conn():
    return sqlite3.connect(DB_PATH)

def init_db():
    with _conn() as c:
        c.execute("""
        CREATE TABLE IF NOT EXISTS sessions (
          user_id TEXT PRIMARY KEY,
          state TEXT NOT NULL,
          data_json TEXT NOT NULL,
          updated_at INTEGER NOT NULL
        );
        """)
        c.commit()

def upsert_session(user_id: str, state: str, data: Dict[str, Any]):
    with _conn() as c:
        c.execute("""
        INSERT INTO sessions(user_id, state, data_json, updated_at)
        VALUES (?, ?, ?, ?)
        ON CONFLICT(user_id) DO UPDATE SET
          state=excluded.state,
          data_json=excluded.data_json,
          updated_at=excluded.updated_at
        """, (user_id, state, json.dumps(data), int(time.time())))
        c.commit()

def get_session(user_id: str) -> Optional[Dict[str, Any]]:
    with _conn() as c:
        cur = c.execute("SELECT user_id, state, data_json FROM sessions WHERE user_id=?", (user_id,))
        row = cur.fetchone()
        if not row:
            return None
        return {"user_id": row[0], "state": row[1], "data": json.loads(row[2])}

def clear_session(user_id: str):
    with _conn() as c:
        c.execute("DELETE FROM sessions WHERE user_id=?", (user_id,))
        c.commit()

def reset_all_sessions():
    """Clear all sessions from database"""
    with _conn() as c:
        c.execute("DELETE FROM sessions")
        c.commit()
    print("[DB] All sessions cleared")
