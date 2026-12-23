import sqlite3

from student import SUBJECTS, Student


class Database:
    def __init__(self, path="students.db"):
        self.conn = sqlite3.connect(path)
        self.conn.execute(
            "CREATE TABLE IF NOT EXISTS students ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, "
            "name TEXT NOT NULL, grp TEXT NOT NULL, "
            "math INTEGER, python INTEGER, db INTEGER)"
        )
        self.conn.commit()

    def add(self, student):
        grades = [student.grades.get(subject) for subject in SUBJECTS]
        self.conn.execute(
            "INSERT INTO students (name, grp, math, python, db) VALUES (?, ?, ?, ?, ?)",
            [student.name, student.group, *grades],
        )
        self.conn.commit()

    def all(self):
        result = []
        for row in self.conn.execute("SELECT * FROM students ORDER BY id"):
            grades = {s: g for s, g in zip(SUBJECTS, row[3:]) if g is not None}
            result.append((row[0], Student(row[1], row[2], grades)))
        return result

    def delete(self, student_id):
        self.conn.execute("DELETE FROM students WHERE id = ?", (student_id,))
        self.conn.commit()