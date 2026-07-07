import sqlite3

# Connect to database
conn = sqlite3.connect("bank.db")
cursor = conn.cursor()

# Create Accounts Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS accounts(
    account_no TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    pin TEXT NOT NULL,
    balance REAL DEFAULT 0,
    mobile TEXT,
    email TEXT
)
""")

# Create Transactions Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS transactions(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    account_no TEXT,
    type TEXT,
    amount REAL,
    date_time TEXT
)
""")

conn.commit()


def get_connection():
    return sqlite3.connect("bank.db")