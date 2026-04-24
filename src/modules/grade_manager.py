# =============================================================
# FILE: src/modules/grade_manager.py
# AUTHOR: Jaweria Shakoor
# DESC: Grade management — add, calculate, report
# =============================================================

from src.models.grade import Grade, AssignmentGrade, ExamGrade, QuizGrade


class GradeManager:
    """Central manager for all grade records."""

    def __init__(self):
        self._records = []   # list of Grade objects

    def add_grade(self, student_id: str, course_id: str, marks: float,
                  grade_type: str = "exam", **kwargs) -> Grade:
        """Add a grade — demonstrates Polymorphism."""
        gt = grade_type.lower()
        if gt == "assignment":
            g = AssignmentGrade(student_id, course_id, marks,
                                assignment_name=kwargs.get("assignment_name", ""))
        elif gt == "quiz":
            g = QuizGrade(student_id, course_id, marks,
                          quiz_no=kwargs.get("quiz_no", 1))
        else:
            g = ExamGrade(student_id, course_id, marks,
                          exam_type=kwargs.get("exam_type", "Final"))
        self._records.append(g)
        return g

    def get_student_grades(self, student_id: str) -> list:
        return [g for g in self._records if g.student_id == student_id]

    def get_course_grades(self, course_id: str) -> list:
        return [g for g in self._records if g.course_id == course_id]

    def get_student_grade_in_course(self, student_id: str, course_id: str):
        for g in self._records:
            if g.student_id == student_id and g.course_id == course_id:
                return g
        return None

    def calculate_student_average(self, student_id: str) -> float:
        gs = self.get_student_grades(student_id)
        if not gs: return 0.0
        return round(sum(g.marks for g in gs) / len(gs), 2)

    def calculate_course_average(self, course_id: str) -> float:
        gs = self.get_course_grades(course_id)
        if not gs: return 0.0
        return round(sum(g.marks for g in gs) / len(gs), 2)

    def get_top_students(self, course_id: str, top_n: int = 3) -> list:
        gs = sorted(self.get_course_grades(course_id),
                    key=lambda g: g.marks, reverse=True)
        return [g.get_summary() for g in gs[:top_n]]

    def get_failing_students(self, course_id: str) -> list:
        return [g.get_summary() for g in self.get_course_grades(course_id)
                if not g.is_passing()]

    def generate_grade_report(self, student_id: str) -> dict:
        gs = self.get_student_grades(student_id)
        gpa = round(sum(g.get_gpa_points() for g in gs) / len(gs), 2) if gs else 0.0
        return {"student_id": student_id, "total_courses": len(gs),
                "average_marks": self.calculate_student_average(student_id),
                "cumulative_gpa": gpa,
                "grades": [g.get_summary() for g in gs]}
