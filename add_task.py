import sqlite3

conn = sqlite3.connect("hrms.db")
cursor = conn.cursor()

cursor.execute(
    "ALTER TABLE candidates ADD COLUMN task TEXT DEFAULT 'No Task Assigned'"
)

conn.commit()
conn.close()

print("Task column added")