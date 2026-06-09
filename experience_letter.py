import sqlite3
from datetime import date

conn = sqlite3.connect("hrms.db")
cursor = conn.cursor()

# Get all approved employees
cursor.execute("""
    SELECT id, name, email, skills, team, task
    FROM candidates
    WHERE status='Approved'
""")

employees = cursor.fetchall()

print("\n===== EXPERIENCE LETTERS =====\n")

for emp in employees:
    emp_id, name, email, skills, team, task = emp

    print("--------------------------------------------------")
    print("           EXPERIENCE LETTER")
    print("--------------------------------------------------")
    print(f"Date: {date.today()}")
    print(f"Employee ID : {emp_id}")
    print(f"Name        : {name}")
    print(f"Email       : {email}")
    print(f"Skills      : {skills}")
    print(f"Team        : {team}")
    print(f"Task        : {task}")
    print("\nThis is to certify that the above employee has worked")
    print("with our organization and performed assigned tasks.")
    print("We wish them all the best for future.")
    print("--------------------------------------------------\n")

conn.close()