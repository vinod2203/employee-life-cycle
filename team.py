import sqlite3

conn = sqlite3.connect("hrms.db")
cursor = conn.cursor()

cursor.execute("UPDATE candidates SET team='Not Assigned' WHERE team IS NULL")

conn.commit()
conn.close()

print("Fixed team values")