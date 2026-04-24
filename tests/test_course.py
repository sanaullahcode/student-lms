# =============================================================
# FILE: tests/test_course.py
# AUTHOR: Hasna Ishtiaq
# DESC: 12 unit tests for Course & CourseManager
# RUN: pytest tests/test_course.py -v
# =============================================================

import pytest, sys
sys.path.insert(0, ".")
from src.modules.course_manager import CourseManager
from src.models.student import Student


@pytest.fixture
def mgr():
    return CourseManager()

@pytest.fixture
def course(mgr):
    return mgr.create_course("Python Programming", "TCH-001", "Learn Python", 3)

@pytest.fixture
def student():
    return Student("Jaweria Shakoor", "jaweria@lms.com", "pass123", "CS-004")


# ── Creation ──────────────────────────────────────────────────
def test_create_course_success(mgr):
    c = mgr.create_course("Data Structures", "TCH-001", credits=3)
    assert c.get_title() == "Data Structures"

def test_create_course_empty_title(mgr):
    with pytest.raises(ValueError):
        mgr.create_course("", "TCH-001")

def test_create_course_invalid_credits_high(mgr):
    with pytest.raises(ValueError):
        mgr.create_course("Math", "TCH-001", credits=10)

def test_create_course_invalid_credits_low(mgr):
    with pytest.raises(ValueError):
        mgr.create_course("Math", "TCH-001", credits=0)

def test_course_id_prefix(course):
    assert course.get_course_id().startswith("CRS-")

# ── Enrollment ────────────────────────────────────────────────
def test_enroll_student_success(mgr, course, student):
    mgr.enroll_student_in_course(student, course.get_course_id())
    assert student.get_user_id() in course.get_roster()

def test_enroll_student_duplicate(mgr, course, student):
    mgr.enroll_student_in_course(student, course.get_course_id())
    with pytest.raises(ValueError):
        mgr.enroll_student_in_course(student, course.get_course_id())

def test_drop_student_success(mgr, course, student):
    mgr.enroll_student_in_course(student, course.get_course_id())
    mgr.drop_student_from_course(student, course.get_course_id())
    assert student.get_user_id() not in course.get_roster()

def test_student_count_updates(mgr, course, student):
    before = course.get_student_count()
    mgr.enroll_student_in_course(student, course.get_course_id())
    assert course.get_student_count() == before + 1

def test_get_course_not_found(mgr):
    with pytest.raises(KeyError):
        mgr.get_course("INVALID-ID")

# ── Materials & listing ───────────────────────────────────────
def test_upload_material(course):
    m = course.upload_material("Week 1 Notes", "PDF", "Some content")
    assert m["title"] == "Week 1 Notes"
    assert len(course.get_materials()) == 1

def test_list_all_courses_count(mgr):
    mgr.create_course("Math", "T1", credits=3)
    mgr.create_course("Physics", "T2", credits=4)
    assert mgr.get_total_courses() == 2
