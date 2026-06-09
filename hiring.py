import sqlite3
from datetime import date

conn = sqlite3.connect("hrms.db")
cursor = conn.cursor()

# Get approved employees
cursor.execute("""
    SELECT id, name, email, skills, team, task
    FROM candidates
    WHERE status='Approved'
""")

employees = cursor.fetchall()

print("\n===== HIRED CANDIDATES =====\n")

for emp in employees:
    emp_id, name, email, skills, team, task = emp

    print("--------------------------------------------------")
    print("                HIRING LETTER")
    print("--------------------------------------------------")
    print(f"Date   : {date.today()}")
    print(f"ID     : {emp_id}")
    print(f"Name   : {name}")
    print(f"Email  : {email}")
    print(f"Skills : {skills}")
    print(f"Team   : {team}")
    print(f"Task   : {task}")

    print("\nStatus : HIRED 🎉")
    print("Welcome to the company!")
    print("--------------------------------------------------\n")

conn.close()