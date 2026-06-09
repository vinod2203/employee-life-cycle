import sqlite3

conn = sqlite3.connect("hrms.db")
cursor = conn.cursor()

try:
    cursor.execute("ALTER TABLE candidates ADD COLUMN update_text TEXT DEFAULT 'No Update'")
    print("update_text column added")
except sqlite3.OperationalError as e:
    print("Skipping:", e)

conn.commit()
conn.close()