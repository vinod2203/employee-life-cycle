import sqlite3

conn = sqlite3.connect("hrms.db")
cursor = conn.cursor()

# Get all employees
cursor.execute("""
    SELECT id, name, email, skills, status, team, task
    FROM candidates
""")

data = cursor.fetchall()

print("\n===== PERFORMANCE REPORT =====\n")

for emp in data:
    emp_id, name, email, skills, status, team, task = emp

    print("--------------------------------------------")
    print(f"ID      : {emp_id}")
    print(f"Name    : {name}")
    print(f"Email   : {email}")
    print(f"Skills  : {skills}")
    print(f"Status  : {status}")
    print(f"Team    : {team}")
    print(f"Task    : {task}")

    # SIMPLE PERFORMANCE LOGIC
    if status == "Approved" and team != "Not Assigned" and task != "No Task Assigned":
        print("Performance : ⭐ Excellent")
    elif status == "Approved":
        print("Performance : 👍 Good")
    elif status == "Pending":
        print("Performance : ⏳ In Progress")
    else:
        print("Performance : ❌ Not Selected")

    print("--------------------------------------------\n")

conn.close()