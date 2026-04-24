# =============================================================
# FILE: tests/test_grade.py
# AUTHOR: Jaweria Shakoor
# DESC: 16 unit tests for Grade classes & GradeManager
# RUN: pytest tests/test_grade.py -v
# =============================================================

import pytest, sys
sys.path.insert(0, ".")
from src.models.grade import Grade, AssignmentGrade, ExamGrade, QuizGrade
from src.modules.grade_manager import GradeManager


@pytest.fixture
def gm():
    return GradeManager()


# ── Grade base class ──────────────────────────────────────────
def test_letter_A_plus():
    assert Grade("S1","C1",95).get_letter_grade() == "A+"

def test_letter_A():
    assert Grade("S1","C1",85).get_letter_grade() == "A"

def test_letter_B():
    assert Grade("S1","C1",75).get_letter_grade() == "B"

def test_letter_C():
    assert Grade("S1","C1",65).get_letter_grade() == "C"

def test_letter_D():
    assert Grade("S1","C1",55).get_letter_grade() == "D"

def test_letter_F():
    assert Grade("S1","C1",40).get_letter_grade() == "F"

def test_is_passing():
    assert Grade("S1","C1",50).is_passing() is True

def test_is_failing():
    assert Grade("S1","C1",49).is_passing() is False

def test_invalid_marks_high():
    with pytest.raises(ValueError):
        Grade("S1","C1",110)

def test_invalid_marks_negative():
    with pytest.raises(ValueError):
        Grade("S1","C1",-5)

# ── Subclass polymorphism ─────────────────────────────────────
def test_assignment_weighted():
    assert AssignmentGrade("S1","C1",80).get_weighted_marks() == 24.0

def test_exam_weighted():
    assert ExamGrade("S1","C1",90).get_weighted_marks() == 63.0

def test_quiz_weighted():
    assert QuizGrade("S1","C1",70).get_weighted_marks() == 7.0

# ── GradeManager ─────────────────────────────────────────────
def test_add_and_retrieve(gm):
    gm.add_grade("S1","C1",80)
    gs = gm.get_student_grades("S1")
    assert len(gs) == 1

def test_student_average(gm):
    gm.add_grade("S1","C1",80)
    gm.add_grade("S1","C2",90)
    assert gm.calculate_student_average("S1") == 85.0

def test_failing_students(gm):
    gm.add_grade("S1","C1",40)
    gm.add_grade("S2","C1",80)
    failing = gm.get_failing_students("C1")
    assert len(failing) == 1
    assert failing[0]["student_id"] == "S1"
