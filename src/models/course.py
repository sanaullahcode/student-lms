# =============================================================
# FILE: src/models/course.py
# AUTHOR: Hasna Ishtiaq
# DESC: Course class. Demonstrates Composition & Encapsulation
# =============================================================

import uuid
from datetime import datetime


class Course:
    """Course entity — stores students, materials, info."""

    def __init__(self, title: str, teacher_id: str, description: str = "", credits: int = 3):
        self._course_id   = "CRS-" + str(uuid.uuid4())[:6].upper()
        self._title       = title
        self._teacher_id  = teacher_id
        self._description = description
        self._credits     = credits
        self._students    = []      # list of student_ids
        self._materials   = []
        self._created_at  = datetime.now().strftime("%Y-%m-%d")
        self._max_cap     = 50

    # ── enrollment ────────────────────────────────────────────
    def enroll_student(self, student_id: str):
        if student_id in self._students:
            raise ValueError("Student already enrolled.")
        if len(self._students) >= self._max_cap:
            raise ValueError("Course is full.")
        self._students.append(student_id)

    def remove_student(self, student_id: str):
        if student_id not in self._students:
            raise ValueError("Student not enrolled in this course.")
        self._students.remove(student_id)

    def get_roster(self)         -> list:  return list(self._students)
    def get_student_count(self)  -> int:   return len(self._students)
    def is_enrolled(self, sid)   -> bool:  return sid in self._students

    # ── materials ─────────────────────────────────────────────
    def upload_material(self, title: str, file_type: str, content: str = "") -> dict:
        mat = {"title": title, "type": file_type, "content": content,
               "uploaded_at": datetime.now().strftime("%Y-%m-%d %H:%M")}
        self._materials.append(mat)
        print(f"Material '{title}' uploaded.")
        return mat

    def get_materials(self) -> list:
        return list(self._materials)

    # ── getters ───────────────────────────────────────────────
    def get_course_id(self)  -> str: return self._course_id
    def get_title(self)      -> str: return self._title
    def get_teacher_id(self) -> str: return self._teacher_id
    def get_credits(self)    -> int: return self._credits

    def get_info(self) -> dict:
        return {"course_id": self._course_id, "title": self._title,
                "teacher_id": self._teacher_id, "description": self._description,
                "credits": self._credits, "students_enrolled": len(self._students),
                "max_capacity": self._max_cap, "materials": len(self._materials),
                "created_at": self._created_at}

    def set_max_capacity(self, cap: int):
        if cap < 1: raise ValueError("Capacity must be at least 1.")
        self._max_cap = cap

    def __str__(self):
        return f"[COURSE] {self._course_id} – {self._title} ({len(self._students)}/{self._max_cap})"
