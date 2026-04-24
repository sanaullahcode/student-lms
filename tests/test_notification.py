# =============================================================
# FILE: tests/test_notification.py
# AUTHOR: Jaweria Shakoor
# DESC: 8 unit tests for NotificationManager
# RUN: pytest tests/test_notification.py -v
# =============================================================

import pytest, sys
sys.path.insert(0, ".")
from src.modules.notification import NotificationManager, Notification


@pytest.fixture
def nm():
    return NotificationManager()


def test_send_notification(nm):
    n = nm.send("S1", "Welcome to LMS!")
    assert n.recipient_id == "S1"
    assert n.is_read is False

def test_inbox_receives_message(nm):
    nm.send("S1", "Hello!")
    assert len(nm.get_inbox("S1")) == 1

def test_unread_count(nm):
    nm.send("S1","Msg 1")
    nm.send("S1","Msg 2")
    assert nm.get_unread_count("S1") == 2

def test_mark_all_read(nm):
    nm.send("S1","Msg")
    nm.mark_all_read("S1")
    assert nm.get_unread_count("S1") == 0

def test_broadcast_reaches_all(nm):
    nm.broadcast(["S1","S2","S3"],"Class cancelled")
    assert len(nm.get_inbox("S1")) == 1
    assert len(nm.get_inbox("S3")) == 1

def test_deadline_alert_type(nm):
    n = nm.send_deadline_alert("S1","Assignment 1","2025-12-01")
    assert n.notif_type == "warning"

def test_grade_alert_type(nm):
    n = nm.send_grade_alert("S1","CS101",85.0)
    assert n.notif_type == "info"

def test_empty_inbox_returns_empty_list(nm):
    assert nm.get_inbox("UNKNOWN") == []
