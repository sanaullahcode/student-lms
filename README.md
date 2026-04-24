# 📚 Student Learning Management System (LMS)

> **Software Construction & Development Lab — Final Project (Week 8–16)**
> Python · OOP · Git/GitHub · PyTest · CLI

---

## 👥 Group Members — Group 3

| # | Name | Role | Contributions |
|---|------|------|--------------|
| 1 | **Sana Ullah** | Lead Developer | Auth module, User/Student/Teacher classes, GitHub setup, Deployment |
| 2 | **Hasna Ishtiaq** | Module Developer | Course/Grade modules, CourseManager, GradeManager, Testing |
| 3 | **Jaweria Shakoor** | Reports & Notifications | ReportGenerator, NotificationManager, test_grade, test_notification |
| 4 | **Shahid Nawaz** | UI & Attendance | AttendanceManager, CLI menu, CSV export, Presentation |

---

## 🎯 Project Overview

A fully object-oriented **Student Learning Management System** built in Python.  
Implements all required software construction practices: OOP, version control, unit testing, modular design, error handling, and deployment.

### Key Features
- ✅ Role-based login — Student & Teacher
- ✅ Student registration, profile, GPA calculator
- ✅ Course creation & enrollment management
- ✅ Grade management (Exam / Assignment / Quiz — Polymorphism)
- ✅ Attendance tracking with eligibility check (75% rule)
- ✅ Notification system with inbox & broadcast
- ✅ Full report card generation
- ✅ CSV export for grades & attendance
- ✅ Announcement system for teachers
- ✅ Password hashing (SHA-256)
- ✅ Exception handling throughout
- ✅ 60 passing PyTest unit tests

---

## ⚙️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.10+ | Main language |
| PyTest | Unit testing (60 tests) |
| JSON | Data persistence |
| Git & GitHub | Version control |
| VS Code | IDE |
| pip | Dependency management |

---

## 📁 Project Structure

```
student-lms/
├── src/
│   ├── models/               # OOP Classes
│   │   ├── user.py           # Base User (Encapsulation)
│   │   ├── student.py        # Inherits User (Inheritance)
│   │   ├── teacher.py        # Inherits User (Inheritance)
│   │   ├── course.py         # Course (Composition)
│   │   └── grade.py          # Grade, AssignmentGrade, ExamGrade, QuizGrade (Polymorphism)
│   ├── modules/              # Business Logic (Modular Design)
│   │   ├── auth.py           # Registration, login, sessions
│   │   ├── course_manager.py # Course CRUD & enrollment
│   │   ├── grade_manager.py  # Grade tracking & GPA
│   │   ├── attendance.py     # Attendance records & eligibility
│   │   ├── report.py         # Report cards & CSV export
│   │   └── notification.py   # Notifications & broadcast (Bonus)
│   └── ui/
│       └── menu.py           # Full CLI interface
├── tests/                    # PyTest — 60 unit tests
│   ├── test_auth.py          # 13 tests
│   ├── test_course.py        # 12 tests
│   ├── test_grade.py         # 16 tests
│   ├── test_attendance.py    # 11 tests
│   └── test_notification.py  #  8 tests
├── data/                     # JSON data files (auto-created)
├── docs/                     # Reports & screenshots
├── main.py                   # Entry point
├── requirements.txt
├── conftest.py
├── .gitignore
└── README.md
```

---

## 🚀 Setup & Run

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/student-lms.git
cd student-lms

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the application
python main.py
```

---

## 🧪 Running Tests

```bash
# Run all 60 tests
pytest tests/ -v

# Run specific file
pytest tests/test_auth.py -v

# Run with coverage report
pytest tests/ --cov=src --cov-report=term-missing
```

**Test Results: 60/60 PASSED ✅**

---

## 🏗️ OOP Concepts Applied

| Concept | Implementation |
|---------|---------------|
| **Classes & Objects** | User, Student, Teacher, Course, Grade, Notification |
| **Inheritance** | `Student(User)`, `Teacher(User)` |
| **Polymorphism** | `Grade` → `AssignmentGrade`, `ExamGrade`, `QuizGrade` — same interface, different behavior |
| **Encapsulation** | Private `_` attributes, public getters/setters |
| **Composition** | `CourseManager` contains `Course` objects; `ReportGenerator` uses `GradeManager` + `AttendanceManager` |
| **Abstraction** | `AuthManager`, `GradeManager` hide internal logic |

---

## 🌿 Git Branching Strategy

```
main          ← stable releases
└── dev       ← integration branch
    ├── feature/auth
    ├── feature/courses
    ├── feature/grades
    ├── feature/attendance
    ├── feature/notifications
    └── feature/ui-cli
```

### Sample Commit History (20 commits)
```
feat: initial project structure and folder setup
feat: add User base class with encapsulation
feat: add Student class inheriting from User
feat: add Teacher class inheriting from User
feat: add Course class with enrollment logic
feat: add Grade, AssignmentGrade, ExamGrade, QuizGrade (polymorphism)
feat: implement AuthManager with register and login
feat: implement CourseManager with CRUD operations
feat: implement GradeManager with GPA calculation
feat: implement AttendanceManager with eligibility check
feat: implement NotificationManager with broadcast
feat: implement ReportGenerator with CSV export
feat: add full CLI menu for Student and Teacher
test: add 13 PyTest cases for auth module
test: add 12 PyTest cases for course module
test: add 16 PyTest cases for grade module
test: add 11 PyTest cases for attendance module
test: add 8 PyTest cases for notification module
fix: handle duplicate email and invalid login errors
refactor: optimize GPA calculation and attendance percentage
docs: update README with full project documentation
feat: final integration and deployment
```

---

## 🐛 Error Handling

All modules use Python exception handling:
- `ValueError` — invalid input (bad email, marks out of range, short password)
- `KeyError` — course/user not found
- `PermissionError` — unauthorized actions (teacher grading wrong course)
- `try/except` blocks in CLI to keep app running on errors

---

## 📄 License

Academic project — Software Construction & Development Lab © 2025  
Group 3 | SANA ULLAH | HASNA ISHTIAQ | JAWERIA SHAKOOR | SHAHID NAWAZ
