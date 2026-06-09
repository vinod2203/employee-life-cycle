import sqlite3

conn = sqlite3.connect("hrms.db")
cursor = conn.cursor()

cursor.execute("""
UPDATE candidates
SET company_email =
SUBSTR(email,1,INSTR(email,'@')-1) || '@company.com'
WHERE company_email IS NULL
OR company_email='Not Assigned'
""")

conn.commit()
conn.close()

print("Company emails fixed successfully")