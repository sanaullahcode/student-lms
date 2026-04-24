# =============================================================
# FILE: tests/test_auth.py
# AUTHOR: Sana Ullah
# DESC: 13 unit tests for AuthManager
# RUN: pytest tests/test_auth.py -v
# =============================================================

import pytest, sys
sys.path.insert(0, ".")
from src.modules.auth import AuthManager


@pytest.fixture
def auth():
    return AuthManager()

@pytest.fixture
def student(auth):
    return auth.register_student("Sana Ullah", "sana@lms.com", "pass123", "CS-001")

@pytest.fixture
def teacher(auth):
    return auth.register_teacher("Dr. Ahmed", "ahmed@lms.com", "pass123", "Computer Science")


# ── Registration ─────────────────────────────────────────────
def test_register_student_success(auth):
    s = auth.register_student("Hasna Ishtiaq", "hasna@lms.com", "pass123", "CS-002")
    assert s.get_name() == "Hasna Ishtiaq"
    assert s.get_role() == "student"

def test_register_student_invalid_email(auth):
    with pytest.raises(ValueError):
        auth.register_student("Test", "bademail", "pass123", "CS-003")

def test_register_student_short_password(auth):
    with pytest.raises(ValueError):
        auth.register_student("Test", "test@lms.com", "abc", "CS-004")

def test_register_student_empty_name(auth):
    with pytest.raises(ValueError):
        auth.register_student("", "test@lms.com", "pass123", "CS-005")

def test_register_teacher_success(auth):
    t = auth.register_teacher("Shahid Nawaz", "shahid@lms.com", "pass123", "IT")
    assert t.get_role() == "teacher"

def test_register_teacher_invalid_email(auth):
    with pytest.raises(ValueError):
        auth.register_teacher("X", "bademail", "pass123", "CS")

def test_duplicate_email_raises(auth, student):
    with pytest.raises(ValueError):
        auth.register_student("Other", "sana@lms.com", "pass123", "CS-099")

# ── Login ─────────────────────────────────────────────────────
def test_student_login_success(auth, student):
    u = auth.login("sana@lms.com", "pass123", "student")
    assert u.is_logged_in() is True

def test_login_wrong_password(auth, student):
    with pytest.raises(ValueError):
        auth.login("sana@lms.com", "wrongpw", "student")

def test_login_wrong_role(auth, student):
    with pytest.raises(ValueError):
        auth.login("sana@lms.com", "pass123", "teacher")

def test_teacher_login_success(auth, teacher):
    u = auth.login("ahmed@lms.com", "pass123", "teacher")
    assert u.get_role() == "teacher"

# ── Session ───────────────────────────────────────────────────
def test_is_authenticated_before_login(auth):
    assert auth.is_authenticated() is False

def test_logout_clears_session(auth, student):
    auth.login("sana@lms.com", "pass123", "student")
    auth.logout()
    assert auth.is_authenticated() is False
