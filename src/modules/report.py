# =============================================================
# FILE: src/modules/report.py
# AUTHOR: Jaweria Shakoor
# DESC: Report generation + CSV export
# =============================================================

import csv, os
from datetime import datetime


class ReportGenerator:
    """Generates reports and exports to CSV."""

    def __init__(self, grade_manager, attendance_manager):
        self.gm  = grade_manager
        self.att = attendance_manager

    def generate_student_report_card(self, student, course_manager) -> dict:
        grade_report = self.gm.generate_grade_report(student.get_user_id())
        att_data = {}
        for cid in student.get_enrolled_courses():
            pct     = self.att.get_attendance_percentage(student.get_user_id(), cid)
            eligible = self.att.is_eligible(student.get_user_id(), cid)
            att_data[cid] = {"percentage": pct, "eligible_for_exam": eligible}
        status = "Good Standing" if grade_report["cumulative_gpa"] >= 2.0 else "Academic Warning"
        return {
            "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
            "student":  student.get_profile(),
            "academics": grade_report,
            "attendance": att_data,
            "overall_status": status,
        }

    def generate_course_report(self, course_id: str) -> dict:
        return {
            "course_id":             course_id,
            "generated_at":          datetime.now().strftime("%Y-%m-%d %H:%M"),
            "average_marks":         self.gm.calculate_course_average(course_id),
            "top_students":          self.gm.get_top_students(course_id),
            "failing_students":      self.gm.get_failing_students(course_id),
            "low_attendance":        self.att.get_low_attendance_students(course_id),
        }

    def export_grades_to_csv(self, student_id: str, filename: str = None) -> str:
        gs = self.gm.get_student_grades(student_id)
        if not gs: raise ValueError("No grades found for this student.")
        os.makedirs("docs", exist_ok=True)
        filename = filename or f"docs/grades_{student_id}_{datetime.now().strftime('%Y%m%d')}.csv"
        with open(filename, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["course_id","marks","letter","gpa_points","status"])
            w.writeheader()
            for g in gs: w.writerow(g.get_summary())
        print(f"Grades exported → {filename}")
        return filename

    def export_attendance_to_csv(self, course_id: str, filename: str = None) -> str:
        summary = self.att.get_course_attendance_summary(course_id)
        os.makedirs("docs", exist_ok=True)
        filename = filename or f"docs/attendance_{course_id}_{datetime.now().strftime('%Y%m%d')}.csv"
        with open(filename, "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["student_id","present","total","percentage"])
            for sid, d in summary.get("student_stats", {}).items():
                w.writerow([sid, d["present"], d["total"], d["percentage"]])
        print(f"Attendance exported → {filename}")
        return filename

    def print_report_card(self, report: dict):
        print("\n" + "="*58)
        print("            STUDENT REPORT CARD")
        print("="*58)
        s = report["student"]
        print(f"  Name    : {s['name']}")
        print(f"  Roll No : {s.get('roll_no','N/A')}")
        print(f"  GPA     : {report['academics']['cumulative_gpa']} / 4.0")
        print(f"  Status  : {report['overall_status']}")
        print(f"  Date    : {report['generated_at']}")
        print("-"*58)
        print("  GRADES:")
        for g in report["academics"]["grades"]:
            print(f"    {g['course_id']:15} {g['marks']:5}/100  {g['letter']}  {g['status']}")
        print("-"*58)
        print("  ATTENDANCE:")
        for cid, d in report["attendance"].items():
            flag = "✓ Eligible" if d["eligible_for_exam"] else "✗ Not Eligible"
            print(f"    {cid:15} {d['percentage']:6.1f}%   {flag}")
        print("="*58 + "\n")
