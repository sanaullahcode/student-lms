# =============================================================
# FILE: src/ui/menu.py
# AUTHOR: Shahid Nawaz
# DESC: Full CLI interface — Student & Teacher dashboards
# =============================================================

from src.modules.auth         import AuthManager
from src.modules.course_manager import CourseManager
from src.modules.grade_manager  import GradeManager
from src.modules.attendance     import AttendanceManager
from src.modules.report         import ReportGenerator
from src.modules.notification   import NotificationManager


def banner():
    print("""
╔══════════════════════════════════════════════════════════╗
║        STUDENT LEARNING MANAGEMENT SYSTEM (LMS)          ║
║              Software Construction Lab — Group 3          ║
║  Sana Ullah | Hasna Ishtiaq | Jaweria Shakoor | Shahid Nawaz ║
╚══════════════════════════════════════════════════════════╝
    """)


def main_menu():
    print("\n┌─── MAIN MENU ──────────────────────────────────────┐")
    print("│  1. Login as Student                                │")
    print("│  2. Login as Teacher                                │")
    print("│  3. Register New Student                            │")
    print("│  4. Register New Teacher                            │")
    print("│  0. Exit                                            │")
    print("└─────────────────────────────────────────────────────┘")
    return input("  Select: ").strip()


def student_menu(name, unread):
    notif = f" [{unread} new]" if unread else ""
    print(f"\n┌─── STUDENT DASHBOARD — {name}{notif} ───")
    print("│  1. View My Profile")
    print("│  2. View All Courses")
    print("│  3. Enroll in a Course")
    print("│  4. View My Grades & GPA")
    print("│  5. View My Attendance")
    print("│  6. View Full Report Card")
    print("│  7. View Notifications")
    print("│  8. Change Password")
    print("│  0. Logout")
    print("└───────────────────────────────────────────")
    return input("  Select: ").strip()


def teacher_menu(name):
    print(f"\n┌─── TEACHER DASHBOARD — {name} ───")
    print("│  1. View My Profile")
    print("│  2. Create New Course")
    print("│  3. Add Grade for Student")
    print("│  4. Record Attendance")
    print("│  5. View Course Report")
    print("│  6. Post Announcement")
    print("│  7. Upload Course Material")
    print("│  8. List My Courses")
    print("│  0. Logout")
    print("└──────────────────────────────────────────")
    return input("  Select: ").strip()


def run_lms():
    banner()
    auth    = AuthManager()
    courses = CourseManager()
    grades  = GradeManager()
    att     = AttendanceManager()
    reports = ReportGenerator(grades, att)
    notifs  = NotificationManager()

    while True:
        try:
            ch = main_menu()

            # ── Exit ──────────────────────────────────────────
            if ch == "0":
                print("\n  Goodbye! — Group 3 LMS\n")
                break

            # ── Register Student ───────────────────────────────
            elif ch == "3":
                print("\n── Register Student ──")
                name    = input("  Full Name     : ").strip()
                email   = input("  Email         : ").strip()
                pw      = input("  Password      : ").strip()
                roll    = input("  Roll Number   : ").strip()
                s = auth.register_student(name, email, pw, roll)
                notifs.send(s.get_user_id(), f"Welcome to LMS, {name}! 🎓")

            # ── Register Teacher ───────────────────────────────
            elif ch == "4":
                print("\n── Register Teacher ──")
                name  = input("  Full Name   : ").strip()
                email = input("  Email       : ").strip()
                pw    = input("  Password    : ").strip()
                dept  = input("  Department  : ").strip()
                t = auth.register_teacher(name, email, pw, dept)
                notifs.send(t.get_user_id(), f"Welcome, Prof. {name}!")

            # ── Student Login ──────────────────────────────────
            elif ch == "1":
                print("\n── Student Login ──")
                email = input("  Email    : ").strip()
                pw    = input("  Password : ").strip()
                user  = auth.login(email, pw, "student")
                uid   = user.get_user_id()

                while True:
                    unread = notifs.get_unread_count(uid)
                    sc = student_menu(user.get_name(), unread)

                    if sc == "0":
                        auth.logout(); break

                    elif sc == "1":
                        print("\n── Profile ──")
                        for k, v in user.get_profile().items():
                            print(f"  {k:15}: {v}")

                    elif sc == "2":
                        print("\n── Available Courses ──")
                        all_c = courses.list_all_courses()
                        if not all_c:
                            print("  No courses available yet.")
                        for c in all_c:
                            print(f"  [{c['course_id']}] {c['title']} | {c['credits']} cr | {c['students_enrolled']} students")

                    elif sc == "3":
                        cid = input("  Enter Course ID: ").strip()
                        courses.enroll_student_in_course(user, cid)
                        notifs.send(uid, f"Enrolled in course {cid} successfully.")

                    elif sc == "4":
                        print("\n── Grades & GPA ──")
                        gs = user.view_grades()
                        if not gs:
                            print("  No grades recorded yet.")
                        else:
                            for cid, marks in gs.items():
                                print(f"  {cid}: {marks}/100  ({user.get_grade_letter(cid)})")
                            print(f"\n  Cumulative GPA: {user.calculate_gpa()} / 4.0")

                    elif sc == "5":
                        print("\n── Attendance ──")
                        att_data = user.view_attendance()
                        if not att_data:
                            print("  No attendance records.")
                        for cid, d in att_data.items():
                            flag = "✓ Eligible" if d["percentage"] >= 75 else "✗ Below 75%"
                            print(f"  {cid}: {d['percentage']}%  ({d['present']}/{d['total']})  {flag}")

                    elif sc == "6":
                        report = reports.generate_student_report_card(user, courses)
                        reports.print_report_card(report)

                    elif sc == "7":
                        print("\n── Notifications ──")
                        inbox = notifs.get_inbox(uid)
                        if not inbox:
                            print("  No notifications.")
                        for n in inbox:
                            print(f"  {n}")
                        notifs.mark_all_read(uid)

                    elif sc == "8":
                        old = input("  Old Password : ").strip()
                        new = input("  New Password : ").strip()
                        if user.change_password(old, new):
                            print("  Password updated successfully.")

            # ── Teacher Login ──────────────────────────────────
            elif ch == "2":
                print("\n── Teacher Login ──")
                email = input("  Email    : ").strip()
                pw    = input("  Password : ").strip()
                user  = auth.login(email, pw, "teacher")
                uid   = user.get_user_id()

                while True:
                    tc = teacher_menu(user.get_name())

                    if tc == "0":
                        auth.logout(); break

                    elif tc == "1":
                        print("\n── Profile ──")
                        for k, v in user.get_profile().items():
                            print(f"  {k:15}: {v}")

                    elif tc == "2":
                        print("\n── Create Course ──")
                        title  = input("  Title         : ").strip()
                        desc   = input("  Description   : ").strip()
                        creds  = int(input("  Credits (1-6) : ").strip())
                        c = courses.create_course(title, uid, desc, creds)
                        user.add_course(c.get_course_id())

                    elif tc == "3":
                        print("\n── Add Grade ──")
                        cid   = input("  Course ID     : ").strip()
                        sid   = input("  Student ID    : ").strip()
                        marks = float(input("  Marks (0-100) : ").strip())
                        gtype = input("  Type (exam/assignment/quiz): ").strip() or "exam"
                        grades.add_grade(sid, cid, marks, grade_type=gtype)
                        notifs.send_grade_alert(sid, cid, marks)
                        print(f"  Grade {marks} recorded.")

                    elif tc == "4":
                        print("\n── Record Attendance ──")
                        cid     = input("  Course ID             : ").strip()
                        ids_raw = input("  All Student IDs (comma-separated): ").strip()
                        prs_raw = input("  Present IDs (comma-separated)    : ").strip()
                        all_ids     = [x.strip() for x in ids_raw.split(",") if x.strip()]
                        present_ids = [x.strip() for x in prs_raw.split(",") if x.strip()]
                        att.bulk_attendance(cid, all_ids, present_ids)

                    elif tc == "5":
                        cid = input("  Course ID: ").strip()
                        r = reports.generate_course_report(cid)
                        print(f"\n  Course       : {r['course_id']}")
                        print(f"  Avg Marks    : {r['average_marks']}")
                        print(f"  Failing      : {len(r['failing_students'])} student(s)")
                        print(f"  Low Att (<75%): {len(r['low_attendance'])} student(s)")

                    elif tc == "6":
                        cid = input("  Course ID    : ").strip()
                        msg = input("  Announcement : ").strip()
                        user.post_announcement(cid, msg)
                        course_obj = courses.get_course(cid)
                        notifs.broadcast(course_obj.get_roster(), f"[{cid}] {msg}")

                    elif tc == "7":
                        cid   = input("  Course ID  : ").strip()
                        title = input("  Material Title: ").strip()
                        ftype = input("  File Type (PDF/Video/Slides): ").strip()
                        course_obj = courses.get_course(cid)
                        course_obj.upload_material(title, ftype)

                    elif tc == "8":
                        my_courses = user.get_courses_taught()
                        if not my_courses:
                            print("  You have no courses yet.")
                        for cid in my_courses:
                            try:
                                c = courses.get_course(cid)
                                print(f"  [{cid}] {c.get_title()} | {c.get_student_count()} students")
                            except KeyError:
                                print(f"  [{cid}] (details not found)")

        except ValueError as e:
            print(f"\n  [Error] {e}")
        except KeyError as e:
            print(f"\n  [Not Found] {e}")
        except PermissionError as e:
            print(f"\n  [Permission Denied] {e}")
        except KeyboardInterrupt:
            print("\n\n  Exiting...\n")
            break
