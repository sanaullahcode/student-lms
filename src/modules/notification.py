# =============================================================
# FILE: src/modules/notification.py
# AUTHOR: Jaweria Shakoor
# DESC: Notification system — deadlines, alerts, announcements
#       Bonus feature: Observer pattern concept
# =============================================================

from datetime import datetime


class Notification:
    """Single notification object."""
    def __init__(self, recipient_id: str, message: str, notif_type: str = "info"):
        self.recipient_id = recipient_id
        self.message      = message
        self.notif_type   = notif_type   # info | warning | alert
        self.timestamp    = datetime.now().strftime("%Y-%m-%d %H:%M")
        self.is_read      = False

    def mark_read(self):
        self.is_read = True

    def to_dict(self) -> dict:
        return {"recipient": self.recipient_id, "message": self.message,
                "type": self.notif_type, "time": self.timestamp,
                "read": self.is_read}

    def __str__(self):
        status = "✓" if self.is_read else "●"
        return f"[{status}][{self.notif_type.upper()}] {self.message}  ({self.timestamp})"


class NotificationManager:
    """Manages and dispatches notifications to users."""

    def __init__(self):
        self._inbox = {}   # {user_id: [Notification]}

    def send(self, recipient_id: str, message: str, notif_type: str = "info") -> Notification:
        n = Notification(recipient_id, message, notif_type)
        self._inbox.setdefault(recipient_id, []).append(n)
        return n

    def broadcast(self, recipient_ids: list, message: str, notif_type: str = "info") -> list:
        """Send same notification to multiple users."""
        return [self.send(rid, message, notif_type) for rid in recipient_ids]

    def send_deadline_alert(self, recipient_id: str, item: str, due_date: str):
        msg = f"Deadline Reminder: '{item}' is due on {due_date}."
        return self.send(recipient_id, msg, notif_type="warning")

    def send_grade_alert(self, recipient_id: str, course_id: str, marks: float):
        msg = f"New grade posted for {course_id}: {marks}/100."
        return self.send(recipient_id, msg, notif_type="info")

    def get_inbox(self, user_id: str) -> list:
        return self._inbox.get(user_id, [])

    def get_unread(self, user_id: str) -> list:
        return [n for n in self.get_inbox(user_id) if not n.is_read]

    def mark_all_read(self, user_id: str):
        for n in self.get_inbox(user_id):
            n.mark_read()

    def get_unread_count(self, user_id: str) -> int:
        return len(self.get_unread(user_id))
