"""
Automated tests for the Student Management System.
Run with: pytest test_students.py -v
"""
import json
import os
import builtins
import pytest

import student_management as sms


@pytest.fixture(autouse=True)
def temp_data_file(tmp_path, monkeypatch):
    """Redirect students.json to a temp file for every test."""
    data_file = tmp_path / "students.json"
    monkeypatch.setattr(sms, "DATA_FILE", str(data_file))
    yield data_file
    if os.path.exists(data_file):
        os.remove(data_file)


def test_load_students_returns_empty_when_no_file():
    """Test 1: loading with no file returns an empty dict."""
    assert sms.load_students() == {}


def test_save_and_load_students_roundtrip():
    """Test 2: saving then loading preserves the data."""
    data = {"S001": {"name": "Ali", "age": 20, "department": "CS", "cgpa": 3.5}}
    sms.save_students(data)
    loaded = sms.load_students()
    assert loaded == data


def test_add_student_stores_record(monkeypatch, capsys):
    """Test 3: add_student stores a new student correctly."""
    answers = iter(["S002", "Sara", "21", "SE", "3.8"])
    monkeypatch.setattr(builtins, "input", lambda _="": next(answers))

    students = {}
    sms.add_student(students)

    assert "S002" in students
    assert students["S002"]["name"] == "Sara"
    assert students["S002"]["department"] == "SE"
    assert students["S002"]["cgpa"] == 3.8


def test_add_student_rejects_duplicate_id(monkeypatch, capsys):
    """Test 4: adding an existing ID is rejected."""
    students = {"S003": {"name": "Bilal", "age": 19, "department": "EE", "cgpa": 3.0}}
    monkeypatch.setattr(builtins, "input", lambda _="": "S003")

    sms.add_student(students)

    captured = capsys.readouterr()
    assert "already exists" in captured.out
    assert students["S003"]["name"] == "Bilal"  # unchanged


def test_delete_student_removes_record(monkeypatch):
    """Test 5: delete_student removes a confirmed record."""
    students = {"S004": {"name": "Hina", "age": 22, "department": "CS", "cgpa": 3.9}}
    answers = iter(["S004", "y"])
    monkeypatch.setattr(builtins, "input", lambda _="": next(answers))

    sms.delete_student(students)

    assert "S004" not in students