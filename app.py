
from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def create_table():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            roll TEXT,
            email TEXT,
            course TEXT,
            phone TEXT
        )
    """)

    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/add", methods=["POST"])
def add_student():
    name = request.form["student_name"]
    roll = request.form["roll_number"]
    email = request.form["email"]
    course = request.form["course"]
    phone = request.form["phone"]

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO students (name, roll, email, course, phone)
        VALUES (?, ?, ?, ?, ?)
    """, (name, roll, email, course, phone))

    conn.commit()
    conn.close()

    return redirect(url_for("view_students"))


@app.route("/students")
def view_students():
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    conn.close()

    return render_template("students.html", students=students)


@app.route("/delete/<int:student_id>")
def delete_student(student_id):
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM students WHERE id = ?", (student_id,))

    conn.commit()
    conn.close()

    return redirect(url_for("view_students"))


@app.route("/edit/<int:student_id>", methods=["GET", "POST"])
def edit_student(student_id):

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    if request.method == "POST":
        name = request.form["student_name"]
        roll = request.form["roll_number"]
        email = request.form["email"]
        course = request.form["course"]
        phone = request.form["phone"]

        cursor.execute("""
            UPDATE students
            SET name=?, roll=?, email=?, course=?, phone=?
            WHERE id=?
        """, (name, roll, email, course, phone, student_id))

        conn.commit()
        conn.close()

        return redirect(url_for("view_students"))

    cursor.execute("SELECT * FROM students WHERE id=?", (student_id,))
    student = cursor.fetchone()

    conn.close()

    if student is None:
        return "Student not found!"

    return render_template("edit.html", student=student)


if __name__ == "__main__":
    create_table()
    app.run(debug=True)

