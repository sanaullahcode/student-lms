# =============================================================
# FILE: src/modules/course_manager.py
# AUTHOR: Hasna Ishtiaq
# DESC: Central course management — create, search, enroll
# =============================================================

from src.models.course import Course


class CourseManager:
    """Manages all Course objects in the system."""

    def __init__(self):
        self._courses = {}   # {course_id: Course}

    def create_course(self, title: str, teacher_id: str,
                      description: str = "", credits: int = 3) -> Course:
        if not title.strip():
            raise ValueError("Course title cannot be empty.")
        if not (1 <= credits <= 6):
            raise ValueError("Credits must be between 1 and 6.")
        c = Course(title.strip(), teacher_id, description, credits)
        self._courses[c.get_course_id()] = c
        print(f"Course '{title}' created. ID: {c.get_course_id()}")
        return c

    def get_course(self, course_id: str) -> Course:
        if course_id not in self._courses:
            raise KeyError(f"Course '{course_id}' not found.")
        return self._courses[course_id]

    def enroll_student_in_course(self, student, course_id: str):
        course = self.get_course(course_id)
        course.enroll_student(student.get_user_id())
        student.enroll_course(course_id)
        print(f"{student.get_name()} enrolled in '{course.get_title()}'.")

    def drop_student_from_course(self, student, course_id: str):
        course = self.get_course(course_id)
        course.remove_student(student.get_user_id())
        student.drop_course(course_id)
        print(f"{student.get_name()} dropped from '{course.get_title()}'.")

    def list_all_courses(self) -> list:
        return [c.get_info() for c in self._courses.values()]

    def search_courses(self, keyword: str) -> list:
        kw = keyword.lower()
        return [c.get_info() for c in self._courses.values()
                if kw in c.get_title().lower()]

    def get_courses_by_teacher(self, teacher_id: str) -> list:
        return [c.get_info() for c in self._courses.values()
                if c.get_teacher_id() == teacher_id]

    def get_total_courses(self) -> int:
        return len(self._courses)

    def delete_course(self, course_id: str):
        if course_id not in self._courses:
            raise KeyError("Course not found.")
        del self._courses[course_id]
        print(f"Course {course_id} deleted.")
