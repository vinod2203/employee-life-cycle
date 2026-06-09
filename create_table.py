import sqlite3

conn = sqlite3.connect('hrms.db')
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE candidates (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    phone TEXT,
    skills TEXT,
    status TEXT DEFAULT 'Pending',
    team TEXT,
    task TEXT,
    update_text TEXT
)
""")

conn.commit()
conn.close()

print("Candidates table created successfully!")