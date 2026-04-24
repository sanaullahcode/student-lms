# =============================================================
# FILE: tests/test_attendance.py
# AUTHOR: Shahid Nawaz
# DESC: 11 unit tests for AttendanceManager
# RUN: pytest tests/test_attendance.py -v
# =============================================================

import pytest, sys
sys.path.insert(0, ".")
from src.modules.attendance import AttendanceManager


@pytest.fixture
def att():
    return AttendanceManager()


def test_record_present(att):
    r = att.record_attendance("C1","S1", present=True)
    assert r["status"] == "Present"

def test_record_absent(att):
    r = att.record_attendance("C1","S1", present=False)
    assert r["status"] == "Absent"

def test_percentage_100(att):
    for _ in range(3): att.record_attendance("C1","S1", True)
    assert att.get_attendance_percentage("S1","C1") == 100.0

def test_percentage_0(att):
    for _ in range(2): att.record_attendance("C1","S1", False)
    assert att.get_attendance_percentage("S1","C1") == 0.0

def test_percentage_mixed(att):
    att.record_attendance("C1","S1", True)
    att.record_attendance("C1","S1", True)
    att.record_attendance("C1","S1", False)
    att.record_attendance("C1","S1", False)
    assert att.get_attendance_percentage("S1","C1") == 50.0

def test_no_records_returns_zero(att):
    assert att.get_attendance_percentage("NOBODY","NOCOURSE") == 0.0

def test_eligible_at_80_percent(att):
    for _ in range(8): att.record_attendance("C1","S1", True)
    for _ in range(2): att.record_attendance("C1","S1", False)
    assert att.is_eligible("S1","C1") is True

def test_not_eligible_at_60_percent(att):
    for _ in range(6): att.record_attendance("C1","S1", True)
    for _ in range(4): att.record_attendance("C1","S1", False)
    assert att.is_eligible("S1","C1") is False

def test_bulk_attendance_count(att):
    results = att.bulk_attendance("C1",["S1","S2","S3"],["S1","S3"])
    assert len(results) == 3

def test_low_attendance_flagged(att):
    att.record_attendance("C1","S1", True)
    att.record_attendance("C1","S1", False)   # S1 = 50%
    att.record_attendance("C1","S2", True)
    att.record_attendance("C1","S2", True)    # S2 = 100%
    low = att.get_low_attendance_students("C1")
    assert any(x["student_id"]=="S1" for x in low)
    assert not any(x["student_id"]=="S2" for x in low)

def test_student_history_multi_course(att):
    att.record_attendance("C1","S1", True)
    att.record_attendance("C2","S1", False)
    assert len(att.get_student_history("S1")) == 2
