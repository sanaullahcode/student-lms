# =============================================================
# FILE: src/models/grade.py
# AUTHOR: Hasna Ishtiaq
# DESC: Grade class with polymorphic grading strategies
# Demonstrates: Polymorphism, Inheritance
# =============================================================


class Grade:
    """Base Grade class — Polymorphism base."""

    def __init__(self, student_id: str, course_id: str, marks: float):
        if not (0 <= marks <= 100):
            raise ValueError("Marks must be between 0 and 100.")
        self.student_id = student_id
        self.course_id = course_id
        self.marks = marks

    def get_letter_grade(self) -> str:
        if self.marks >= 90: return "A+"
        elif self.marks >= 80: return "A"
        elif self.marks >= 70: return "B"
        elif self.marks >= 60: return "C"
        elif self.marks >= 50: return "D"
        else: return "F"

    def get_gpa_points(self) -> float:
        scale = {"A+": 4.0, "A": 4.0, "B": 3.0, "C": 2.0, "D": 1.0, "F": 0.0}
        return scale.get(self.get_letter_grade(), 0.0)

    def is_passing(self) -> bool:
        return self.marks >= 50

    def get_summary(self) -> dict:
        return {
            "student_id": self.student_id,
            "course_id": self.course_id,
            "marks": self.marks,
            "letter": self.get_letter_grade(),
            "gpa_points": self.get_gpa_points(),
            "status": "Pass" if self.is_passing() else "Fail",
        }

    def __str__(self):
        return f"Grade[{self.course_id}]: {self.marks}/100 ({self.get_letter_grade()})"


class AssignmentGrade(Grade):
    """Grade for assignments — weighted 30%."""
    def __init__(self, student_id, course_id, marks, assignment_name=""):
        super().__init__(student_id, course_id, marks)
        self.assignment_name = assignment_name
        self.weight = 0.30

    def get_weighted_marks(self) -> float:
        return round(self.marks * self.weight, 2)

    def __str__(self):
        return f"Assignment[{self.assignment_name}]: {self.marks}/100 (weighted: {self.get_weighted_marks()})"


class ExamGrade(Grade):
    """Grade for exams — weighted 70%."""
    def __init__(self, student_id, course_id, marks, exam_type="Final"):
        super().__init__(student_id, course_id, marks)
        self.exam_type = exam_type
        self.weight = 0.70

    def get_weighted_marks(self) -> float:
        return round(self.marks * self.weight, 2)

    def __str__(self):
        return f"Exam[{self.exam_type}]: {self.marks}/100 (weighted: {self.get_weighted_marks()})"


class QuizGrade(Grade):
    """Grade for quizzes — weighted 10%."""
    def __init__(self, student_id, course_id, marks, quiz_no=1):
        super().__init__(student_id, course_id, marks)
        self.quiz_no = quiz_no
        self.weight = 0.10

    def get_weighted_marks(self) -> float:
        return round(self.marks * self.weight, 2)

    def __str__(self):
        return f"Quiz[{self.quiz_no}]: {self.marks}/100 (weighted: {self.get_weighted_marks()})"
