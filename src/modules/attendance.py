# =============================================================
# FILE: src/modules/attendance.py
# AUTHOR: Shahid Nawaz
# DESC: Attendance tracking — record, calculate, report
# =============================================================

from datetime import datetime


class AttendanceManager:
    """Tracks attendance for all students across all courses."""

    def __init__(self):
        # {course_id: [{date, student_id, status}]}
        self._records = {}

    def record_attendance(self, course_id: str, student_id: str, present: bool) -> dict:
        """Record single student attendance for a course."""
        if course_id not in self._records:
            self._records[course_id] = []
        rec = {
            "date":       datetime.now().strftime("%Y-%m-%d"),
            "student_id": student_id,
            "status":     "Present" if present else "Absent",
        }
        self._records[course_id].append(rec)
        return rec

    def bulk_attendance(self, course_id: str, student_ids: list, present_ids: list) -> list:
        """Record attendance for multiple students at once."""
        results = []
        for sid in student_ids:
            r = self.record_attendance(course_id, sid, sid in present_ids)
            results.append(r)
        print(f"Attendance recorded for {len(student_ids)} students in {course_id}.")
        return results

    def get_attendance_percentage(self, student_id: str, course_id: str) -> float:
        """Return attendance % for a student in a course."""
        recs = [r for r in self._records.get(course_id, [])
                if r["student_id"] == student_id]
        if not recs: return 0.0
        present = sum(1 for r in recs if r["status"] == "Present")
        return round((present / len(recs)) * 100, 2)

    def get_course_attendance_summary(self, course_id: str) -> dict:
        recs  = self._records.get(course_id, [])
        dates = list({r["date"] for r in recs})
        stats = {}
        for r in recs:
            sid = r["student_id"]
            stats.setdefault(sid, {"present": 0, "total": 0})
            stats[sid]["total"] += 1
            if r["status"] == "Present":
                stats[sid]["present"] += 1
        for sid, d in stats.items():
            d["percentage"] = round((d["present"] / d["total"]) * 100, 2)
        return {"course_id": course_id, "total_sessions": len(dates),
                "student_stats": stats}

    def get_low_attendance_students(self, course_id: str, threshold: float = 75.0) -> list:
        summary = self.get_course_attendance_summary(course_id)
        return [{"student_id": sid, "percentage": d["percentage"]}
                for sid, d in summary["student_stats"].items()
                if d["percentage"] < threshold]

    def is_eligible(self, student_id: str, course_id: str, min_pct: float = 75.0) -> bool:
        return self.get_attendance_percentage(student_id, course_id) >= min_pct

    def get_student_history(self, student_id: str) -> list:
        history = []
        for cid, recs in self._records.items():
            for r in recs:
                if r["student_id"] == student_id:
                    history.append({**r, "course_id": cid})
        return history
