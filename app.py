
from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = "hrms_secret_key"


# ---------------- LOGIN PAGE ----------------
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if username == "admin" and password == "admin":
            session['user'] = username
            return redirect('/employees')
        else:
            return "Invalid Login ❌"

    return render_template('login.html')


# ---------------- LOGOUT ----------------
@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect('/login')


# ---------------- HOME ----------------
@app.route('/')
def home():
    return redirect('/login')


# ---------------- LOGIN CHECK ----------------
def login_required():
    return 'user' in session


# ---------------- EMPLOYEES ----------------
@app.route('/employees')
def employees():

    if not login_required():
        return redirect('/login')

    conn = sqlite3.connect('hrms.db')
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, name, email, phone, skills,
               status, team, task,
               company_email, update_text
        FROM candidates
    """)

    data = cursor.fetchall()

    conn.close()

    return render_template('employees.html',
                           candidates=data)


# ---------------- ADD CANDIDATES ----------------
@app.route('/candidates', methods=['GET', 'POST'])
def candidates():

    if not login_required():
        return redirect('/login')

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        skills = request.form['skills']

        company_email = email.split('@')[0] + "@company.com"

        conn = sqlite3.connect('hrms.db')
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO candidates
            (name,email,phone,skills,
             status,team,task,
             company_email,update_text)

            VALUES
            (?, ?, ?, ?,
             'Pending',
             'Not Assigned',
             'No Task Assigned',
             ?,
             'No Update')
        """, (name, email, phone,
              skills, company_email))

        conn.commit()
        conn.close()

        return redirect('/employees')

    return render_template('candidates.html')


# ---------------- APPROVE ----------------
@app.route('/approve/<int:id>')
def approve(id):

    if not login_required():
        return redirect('/login')

    conn = sqlite3.connect('hrms.db')
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE candidates
        SET status='Approved'
        WHERE id=?
    """, (id,))

    conn.commit()
    conn.close()

    return redirect('/employees')


# ---------------- REJECT ----------------
@app.route('/reject/<int:id>')
def reject(id):

    if not login_required():
        return redirect('/login')

    conn = sqlite3.connect('hrms.db')
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE candidates
        SET status='Rejected'
        WHERE id=?
    """, (id,))

    conn.commit()
    conn.close()

    return redirect('/employees')


# ---------------- TERMINATE ----------------
@app.route('/terminate/<int:id>')
def terminate(id):

    if not login_required():
        return redirect('/login')

    conn = sqlite3.connect('hrms.db')
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE candidates
        SET status='Terminated'
        WHERE id=?
    """, (id,))

    conn.commit()
    conn.close()

    return redirect('/employees')


# ---------------- DAILY UPDATE ----------------
@app.route('/update/<int:id>', methods=['POST'])
def update(id):

    if not login_required():
        return redirect('/login')

    update_text = request.form['update_text']

    conn = sqlite3.connect('hrms.db')
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE candidates
        SET update_text=?
        WHERE id=?
    """, (update_text, id))

    conn.commit()
    conn.close()

    return redirect('/employees')


# ---------------- DASHBOARD ----------------
@app.route('/dashboard')
def dashboard():

    if not login_required():
        return redirect('/login')

    conn = sqlite3.connect('hrms.db')
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM candidates")
    total = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*)
        FROM candidates
        WHERE status='Approved'
    """)
    approved = cursor.fetchone()[0]

    cursor.execute("""
        SELECT COUNT(*)
        FROM candidates
        WHERE status='Pending'
    """)
    pending = cursor.fetchone()[0]

    conn.close()

    return render_template(
        'dashboard.html',
        total=total,
        approved=approved,
        pending=pending
    )


# ---------------- RUN ----------------
if __name__ == "__main__":
    app.run(debug=True)
