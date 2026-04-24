# =============================================================
# FILE: src/models/teacher.py
# AUTHOR: Jaweria Shakoor
# DESC: Teacher – inherits User. Demonstrates Inheritance
# =============================================================

from src.models.user import User


class Teacher(User):
    """Teacher inherits from User."""

    def __init__(self, name, email, password, department):
        super().__init__(name, email, password, role="teacher")
        self.department      = department
        self._courses_taught = []
        self._announcements  = []

    # ── course management ─────────────────────────────────────
    def add_course(self, course_id: str):
        if course_id not in self._courses_taught:
            self._courses_taught.append(course_id)

    def remove_course(self, course_id: str):
        if course_id in self._courses_taught:
            self._courses_taught.remove(course_id)

    def get_courses_taught(self) -> list:
        return list(self._courses_taught)

    def teaches(self, course_id: str) -> bool:
        return course_id in self._courses_taught

    # ── announcements ─────────────────────────────────────────
    def post_announcement(self, course_id: str, message: str) -> dict:
        if course_id not in self._courses_taught:
            raise PermissionError("You do not teach this course.")
        ann = {"course_id": course_id, "message": message, "by": self._name}
        self._announcements.append(ann)
        print(f"Announcement posted for {course_id}.")
        return ann

    def get_announcements(self) -> list:
        return list(self._announcements)

    # ── grading + attendance ──────────────────────────────────
    def grade_student(self, student, course_id: str, marks: float):
        if course_id not in self._courses_taught:
            raise PermissionError("You do not teach this course.")
        student.add_grade(course_id, marks)
        print(f"Grade {marks} added for {student.get_name()} in {course_id}.")

    def take_attendance(self, students: list, course_id: str, present_ids: list):
        if course_id not in self._courses_taught:
            raise PermissionError("You do not teach this course.")
        for s in students:
            s.mark_attendance(course_id, s.get_user_id() in present_ids)
        print(f"Attendance recorded for {len(students)} students in {course_id}.")

    # ── profile ───────────────────────────────────────────────
    def get_profile(self) -> dict:
        p = super().get_profile()
        p["department"] = self.department
        p["courses_count"] = len(self._courses_taught)
        return p

    def __str__(self):
        return f"[TEACHER] {self._name} | Dept: {self.department}"
