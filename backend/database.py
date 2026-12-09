import sqlite3 

DB_FILE = "bank.db"

def get_connection(): 
    conn = sqlite3.connect(DB_FILE)     # opens bank.db (creates it if missing)
    conn.row_factory = sqlite3.Row      # lets us read rows like row["amount"]
    return conn

def init_db(): 
    with get_connection() as conn:      # "with" saves (commits) changes automatically  
        conn.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            type TEXT NOT NULL,
            amount REAL NOT NULL, 
            created_at TEXT DEFAULT CURRENT_TIMESTAMP 
            )
        """)