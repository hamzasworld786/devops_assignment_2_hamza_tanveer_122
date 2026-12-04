"""
Simple Student Management System (console, Python 3)
Features: Add, View all, Update, Delete students.
Data is saved to students.json so it persists between runs.
"""

import json
import os

DATA_FILE = "students.json"


# ---------- Persistence ----------
def load_students():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return {}
    return {}


def save_students(students):
    with open(DATA_FILE, "w") as f:
        json.dump(students, f, indent=2)


# ---------- Input helpers ----------
def ask(prompt, required=True, default=None):
    """Prompt for text. When updating, an empty input keeps the default."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        if default is not None:
            return default
        if not required:
            return ""
        print("  This field cannot be empty.")


def ask_int(prompt, low, high, default=None):
    while True:
        value = input(prompt).strip()
        if not value and default is not None:
            return default
        if value.isdigit() and low <= int(value) <= high:
            return int(value)
        print(f"  Enter a whole number between {low} and {high}.")


def ask_gpa(prompt, default=None):
    while True:
        value = input(prompt).strip()
        if not value and default is not None:
            return default
        try:
            gpa = float(value)
            if 0.0 <= gpa <= 4.0:
                return gpa
        except ValueError:
            pass
        print("  Enter a CGPA between 0.0 and 4.0.")


# ---------- CRUD operations ----------
def add_student(students):
    print("\n--- Add Student ---")
    student_id = ask("Student ID: ")
    if not student_id.isalnum():
        print("  Student ID must be alphanumeric.")
        return
    if student_id in students:
        print("  A student with this ID already exists.")
        return
    students[student_id] = {
        "name": ask("Name: "),
        "age": ask_int("Age: ", 15, 100),
        "department": ask("Department: "),
        "cgpa": ask_gpa("CGPA (0.0 - 4.0): "),
    }
    save_students(students)
    print("  Student added successfully.")


def view_students(students):
    print("\n--- All Students ---")
    if not students:
        print("  No records found.")
        return
    print(f"{'ID':<10}{'Name':<22}{'Age':<6}{'Department':<20}{'CGPA':<5}")
    print("-" * 63)
    for sid, s in sorted(students.items()):
        print(f"{sid:<10}{s['name']:<22}{s['age']:<6}{s['department']:<20}{s['cgpa']:<5}")
    print(f"\nTotal students: {len(students)}")


def update_student(students):
    print("\n--- Update Student ---")
    student_id = ask("Enter Student ID to update: ")
    if student_id not in students:
        print("  Student not found.")
        return
    s = students[student_id]
    print("  (Press Enter to keep the current value, or type a new one)")
    s["name"] = ask(f"Name [{s['name']}]: ", default=s["name"])
    s["age"] = ask_int(f"Age [{s['age']}]: ", 15, 100, default=s["age"])
    s["department"] = ask(f"Department [{s['department']}]: ", default=s["department"])
    s["cgpa"] = ask_gpa(f"CGPA [{s['cgpa']}]: ", default=s["cgpa"])
    save_students(students)
    print("  Student updated successfully.")


def delete_student(students):
    print("\n--- Delete Student ---")
    student_id = ask("Enter Student ID to delete: ")
    if student_id not in students:
        print("  Student not found.")
        return
    confirm = input(f"  Delete '{students[student_id]['name']}'? (y/n): ").strip().lower()
    if confirm not in ("y", "n"):
        print("  Invalid input. Deletion cancelled.")
        return
    if confirm == "y":
        del students[student_id]
        save_students(students)
        print("  Student deleted successfully.")
    else:
        print("  Deletion cancelled.")

def print_menu():
    print("\n===== Student Management System =====")
    print("1. Add a student")
    print("2. View all students")
    print("3. Update student information")
    print("4. Delete a student")
    print("5. Exit")

# ---------- Main menu ----------
def main():
    students = load_students()
    actions = {
        "1": add_student,
        "2": view_students,
        "3": update_student,
        "4": delete_student,
    }
    while True:
        print_menu()
        choice = input("Choose an option (1-5): ").strip()
        if choice == "5":
            print("Goodbye!")
            break
        action = actions.get(choice)
        if action:
            action(students)
        else:
            print("  Invalid choice. Please select 1-5.")


if __name__ == "__main__":
    main()
