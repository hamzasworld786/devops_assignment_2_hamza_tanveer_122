"""
Flask web wrapper around the Student Management System.
Exposes the four CRUD functions via HTTP so the app can be containerized
and accessed through a browser.
"""
from flask import Flask, request, jsonify, redirect
import student_management as sms

app = Flask(__name__)

@app.route("/")
def index():
    return redirect("/students")

@app.route("/students", methods=["GET"])
@app.route("/students", methods=["GET"])
def list_students():
    students = sms.load_students()
    rows = ""
    for sid, s in sorted(students.items()):
        rows += f"""
        <tr>
            <td>{sid}</td>
            <td>
                <form method="POST" action="/students/{sid}/update" style="display:inline">
                    <input name="name" value="{s['name']}" size="10">
                    <input name="age" type="number" value="{s['age']}" size="3">
                    <input name="department" value="{s['department']}" size="8">
                    <input name="cgpa" type="number" step="0.01" value="{s['cgpa']}" size="4">
                    <button>Update</button>
                </form>
            </td>
            <td>
                <form method="POST" action="/students/{sid}/delete" style="display:inline">
                    <button>Delete</button>
                </form>
            </td>
        </tr>
        """
    return f"""
    <h2>Student Management System — v2.0</h2>
    <form method="POST" action="/students/add">
        ID: <input name="id" required>
        Name: <input name="name" required>
        Age: <input name="age" type="number" required>
        Dept: <input name="department" required>
        CGPA: <input name="cgpa" type="number" step="0.01" required>
        <button>Add</button>
    </form>
    <hr>
    <table border="1" cellpadding="6">
        <tr><th>ID</th><th>Name / Age / Dept / CGPA</th><th>Action</th></tr>
        {rows}
    </table>
    """

@app.route("/students/add", methods=["POST"])
def add():
    students = sms.load_students()
    sid = request.form["id"].strip()
    if sid in students:
        return "Student ID already exists. <a href='/students'>Back</a>"
    students[sid] = {
        "name": request.form["name"],
        "age": int(request.form["age"]),
        "department": request.form["department"],
        "cgpa": float(request.form["cgpa"]),
    }
    sms.save_students(students)
    return redirect("/students")

@app.route("/students/<sid>/update", methods=["POST"])
def update(sid):
    students = sms.load_students()
    if sid not in students:
        return "Not found. <a href='/students'>Back</a>"
    students[sid]["name"] = request.form.get("name", students[sid]["name"])
    students[sid]["age"] = int(request.form.get("age", students[sid]["age"]))
    students[sid]["department"] = request.form.get("department", students[sid]["department"])
    students[sid]["cgpa"] = float(request.form.get("cgpa", students[sid]["cgpa"]))
    sms.save_students(students)
    return redirect("/students")

@app.route("/students/<sid>/delete", methods=["POST"])
def delete(sid):
    students = sms.load_students()
    if sid in students:
        del students[sid]
        sms.save_students(students)
    return redirect("/students")

@app.route("/health")
def health():
    return jsonify(status="ok")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)