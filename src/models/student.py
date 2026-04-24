# =============================================================
# FILE: src/models/student.py
# AUTHOR: Sana Ullah
# DESC: Student – inherits User. Demonstrates Inheritance
# =============================================================

from src.models.user import User


class Student(User):
    """Student inherits from User."""

    def __init__(self, name, email, password, roll_no):
        super().__init__(name, email, password, role="student")
        self.roll_no          = roll_no
        self._courses         = []       # list of course_ids
        self._grades          = {}       # {course_id: float}
        self._attendance      = {}       # {course_id: {present, total}}

    # ── enrollment ────────────────────────────────────────────
    def enroll_course(self, course_id: str):
        if course_id in self._courses:
            raise ValueError("Already enrolled in this course.")
        self._courses.append(course_id)
        self._attendance[course_id] = {"present": 0, "total": 0}

    def drop_course(self, course_id: str):
        if course_id not in self._courses:
            raise ValueError("Not enrolled in this course.")
        self._courses.remove(course_id)

    def get_enrolled_courses(self) -> list:
        return list(self._courses)

    # ── grades ────────────────────────────────────────────────
    def add_grade(self, course_id: str, marks: float):
        if course_id not in self._courses:
            raise ValueError("Student not enrolled in this course.")
        if not (0 <= marks <= 100):
            raise ValueError("Marks must be 0–100.")
        self._grades[course_id] = marks

    def view_grades(self) -> dict:
        return dict(self._grades)

    def get_grade_letter(self, course_id: str) -> str:
        m = self._grades.get(course_id)
        if m is None: return "N/A"
        if m >= 90: return "A+"
        if m >= 80: return "A"
        if m >= 70: return "B"
        if m >= 60: return "C"
        if m >= 50: return "D"
        return "F"

    def calculate_gpa(self) -> float:
        if not self._grades: return 0.0
        avg = sum(self._grades.values()) / len(self._grades)
        return round((avg / 100) * 4.0, 2)

    # ── attendance ────────────────────────────────────────────
    def mark_attendance(self, course_id: str, present: bool):
        if course_id not in self._attendance:
            self._attendance[course_id] = {"present": 0, "total": 0}
        self._attendance[course_id]["total"] += 1
        if present:
            self._attendance[course_id]["present"] += 1

    def get_attendance_percentage(self, course_id: str) -> float:
        data = self._attendance.get(course_id)
        if not data or data["total"] == 0: return 0.0
        return round((data["present"] / data["total"]) * 100, 2)

    def view_attendance(self) -> dict:
        result = {}
        for cid, d in self._attendance.items():
            result[cid] = {**d, "percentage": self.get_attendance_percentage(cid)}
        return result

    # ── profile ───────────────────────────────────────────────
    def get_profile(self) -> dict:
        p = super().get_profile()
        p["roll_no"] = self.roll_no
        p["gpa"]     = self.calculate_gpa()
        p["courses"]  = len(self._courses)
        return p

    def __str__(self):
        return f"[STUDENT] {self._name} | Roll: {self.roll_no} | GPA: {self.calculate_gpa()}"
