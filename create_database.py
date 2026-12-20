import sqlite3

DATABASE = "database.db"

conn = sqlite3.connect(DATABASE)
cursor = conn.cursor()

# Users Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL,
    
    email TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    role TEXT NOT NULL DEFAULT 'patient'
)
""")

conn.commit()
conn.close()

print("database.db created successfully.")
print("Users table created successfully.")