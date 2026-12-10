import logging
import sqlite3

# Separate DB file so tests for vulnerable and fixed code do not collide
DB = "fixed_task1.db"
logger = logging.getLogger(__name__)


def init():
    # Open a connection to the SQLite database file
    conn = sqlite3.connect(DB)
    try:
        # Enforce unique usernames and create the users table if missing
        conn.execute(
            "CREATE TABLE IF NOT EXISTS users ("
            "id INTEGER PRIMARY KEY, "
            "username TEXT UNIQUE, "
            "password TEXT)"
        )
        # Insert the default test user safely using ? placeholders
        conn.execute(
            "INSERT OR IGNORE INTO users(username, password) VALUES(?, ?)",
            ("alice", "alicepass"),
        )
        # Persist schema and seed data
        conn.commit()
    finally:
        # Always close the connection even if an error occurs
        conn.close()


def login(username, password):
    # Reject non-string inputs early before querying the database
    if not isinstance(username, str) or not isinstance(password, str):
        return False

    conn = sqlite3.connect(DB)
    try:
        # Use ? placeholders so inputs stay data values, never SQL syntax
        sql = "SELECT id FROM users WHERE username=? AND password=?"
        row = conn.execute(sql, (username, password)).fetchone()
        # True if a matching row tuple was returned, False if None
        return row is not None
    except sqlite3.Error as exc:
        # Log errors internally without leaking SQL details to callers
        logger.error("Authentication query failed: %s", exc)
        return False
    finally:
        conn.close()