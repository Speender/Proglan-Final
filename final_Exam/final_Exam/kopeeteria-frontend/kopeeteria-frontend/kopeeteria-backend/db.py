import sqlite3

DB_FILE = "kopeeteria.db"

def get_db_connection():
    """Helper to get a database connection."""
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize the database table."""
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            orderName TEXT NOT NULL,
            price REAL NOT NULL,
            discounted INTEGER NOT NULL
        )
    ''')
    conn.commit()
    conn.close()