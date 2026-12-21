<div align="center">

# 🎓 Student Learning Management System

### Software Quality Engineering Edition

**Know your exam eligibility *before* the next class happens.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Interface](https://img.shields.io/badge/Interface-CLI-222222)
![Tests](https://img.shields.io/badge/Regression_Tests-60-0A9EDC?logo=pytest&logoColor=white)
![SQE](https://img.shields.io/badge/SQE_Checks-8-6f42c1)
![Threshold](https://img.shields.io/badge/Attendance-75%25-orange)

[Overview](#-overview) •
[Features](#-features) •
[Exam Readiness](#-exam-readiness-desk) •
[Architecture](#-architecture) •
[Testing](#-quality-assurance) •
[Setup](#-getting-started) •
[Team](#-team)

</div>

---

```console
sana@sqe-lab:~$ whoami
Sana Ullah — Software Engineering Student
Software Development | Cybersecurity | Artificial Intelligence

sana@sqe-lab:~$ cat focus.txt
Software Quality Engineering · OOP Architecture · Python · Automated Testing
```

## 📌 Overview

A Python academic management application built with **Object-Oriented Programming** and a modular design. It manages students, teachers, courses, attendance, grades, notifications and reports.

The SQE edition adds the **Exam Readiness Desk**: it checks attendance against a **75% requirement** and simulates the next class **without changing any record**.

| 🧪 Regression Tests | ✅ SQE Checks | 🔁 Defect Retests | 📝 Assigned Manual Cases |
|:---:|:---:|:---:|:---:|
| **60** | **8** | **5** | **18** |

## ✨ Features

| Module | What it does |
|---|---|
| 🔐 Authentication | Student and teacher login, sessions, SHA-256 password hashing |
| 👨‍🎓 Students | Registration and profile management |
| 📚 Courses | Course creation, retrieval and validated enrollment |
| 📊 Grades | Exam, assignment and quiz grades with GPA calculation |
| 🗓️ Attendance | Present/absent records, percentages, 75% eligibility |
| 🔔 Notifications | Inbox, broadcasts and teacher announcements |
| 🧾 Reports | Report cards and CSV exports for grades and attendance |

## 🎯 Exam Readiness Desk

```
Attendance % = (Present Classes / Total Classes) × 100
```

| Attendance | Status |
|---|---|
| 75% or above | 🟢 Eligible |
| Below 75% | 🔴 At Risk |
| No records | ⚪ No Record |

### "What if I attend the next class?"

| | Current | Preview |
|---|:---:|:---:|
| Present / Total | 2 / 3 | 3 / 4 |
| Attendance | 66.67% | **75.00%** |
| Status | 🔴 At Risk | 🟢 Eligible |

```mermaid
flowchart LR
    A[Current record: 2/3] --> B[Preview: mark P]
    B --> C[Forecast: 3/4]
    C --> D{Save?}
    D -- No --> A
    D -- Yes, option 3 --> E[Record updated: 3/4]
```

> 🛡️ **Read-only guarantee:** a preview never modifies attendance. Records change only when you explicitly save.

<details>
<summary><b>▶️ Live demo steps</b></summary>

| Step | Action | Expected result |
|:---:|---|---|
| 1 | Press `1` to open the board | `S02` shows 2/3 |
| 2 | Press `2` to preview | Preview starts |
| 3 | Select `S02`, enter `P` | Forecast shows 3/4 |
| 4 | Open the board again | Record is still 2/3 |
| 5 | Press `3` to save | Attendance is saved |
| 6 | Open the board again | Record shows 3/4 |

`9` resets the fictional in-memory demo records and `0` exits. CSV exports are saved in `demo_exports/` and are not deleted by a reset.

</details>

## 🏗️ Architecture

The original LMS is layered into **Models → Modules → UI**, with JSON persistence. The readiness extension uses a CLI adaptation of **MVVM**:

```mermaid
flowchart TD
    U([User]) --> V[CLI View]
    V --> VM[ViewModel]
    VM --> M[Model]
    M --> AS[Attendance Service]
    M --> RS[Reporting Service]
    AS --> O([Result / Output])
    RS --> O
```

### OOP principles

| Principle | Implementation |
|---|---|
| Encapsulation | Private attributes with controlled access |
| Inheritance | `Student(User)`, `Teacher(User)` |
| Polymorphism | Specialised grade types behind one interface |
| Composition | `CourseManager` and `ReportGenerator` relationships |
| Abstraction | `AuthManager`, `GradeManager` |

```mermaid
classDiagram
    Grade <|-- AssignmentGrade
    Grade <|-- ExamGrade
    Grade <|-- QuizGrade
    User <|-- Student
    User <|-- Teacher
```

## 🧪 Quality Assurance

**Regression suite (PyTest)**

| Area | Tests |
|---|:---:|
| Authentication | 13 |
| Course Management | 12 |
| Grade Management | 16 |
| Attendance | 11 |
| Notifications | 8 |
| **Total** | **60** |

**SQE suite (unittest)** covers the exact 75% boundary, missing records, read-only simulation, attendance recording, invalid IDs and statuses, grade ranges, reporting and defect retests.

**Techniques:** functional testing · boundary-value analysis · input validation · regression testing · defect reproduction and retesting · data integrity checks

> ℹ️ The 18 manual cases are assigned responsibilities, not claimed as executed without evidence.

## 🚀 Getting Started

**Requirements:** Python 3.10+, Git, pip (Windows, Linux or macOS)

```bash
git clone https://github.com/YOUR_USERNAME/student-lms.git
cd student-lms
pip install -r requirements.txt
```

| Task | Command |
|---|---|
| Run the LMS | `python main.py` |
| Run Exam Readiness Desk | `python readiness.py` |
| Regression tests | `pytest tests/ -v` |
| SQE checks | `python -m unittest discover -s qa -v` |
| Coverage report (needs `pytest-cov`) | `pytest tests/ --cov=src --cov-report=term-missing` |

On Windows you can use `py -3` in place of `python`. The Readiness Desk demo needs no login or third-party packages.

## 📁 Project Structure

```
student-lms/
├── src/
│   ├── models/      # user, student, teacher, course, grade
│   ├── modules/     # auth, course_manager, grade_manager,
│   │                # attendance, report, notification
│   └── ui/          # menu
├── tests/           # PyTest regression suite
├── qa/              # SQE automated tests
├── data/
├── docs/
├── demo_exports/
├── main.py
├── readiness.py
├── conftest.py
├── requirements.txt
└── README.md
```

## 🌿 Git Workflow

```
main
└── dev
    ├── feature/auth
    ├── feature/courses
    ├── feature/grades
    ├── feature/attendance
    ├── feature/notifications
    ├── feature/ui-cli
    └── feature/exam-readiness
```

## ⚠️ Error Handling

| Exception | Used for |
|---|---|
| `ValueError` | Invalid input or out-of-range marks |
| `KeyError` | Missing users or courses |
| `PermissionError` | Unauthorised operations |

Runtime errors in the CLI are handled with `try` / `except`.

## 👥 Team

** — Software Quality Engineering**

| Member | Role | Responsibilities |
|---|---|---|
| **Sana Ullah** | Team Lead | Integration, architecture, course roster, eligibility |
| HAsna Ishtiaq | Attendance Workflow | No-record state, preview, recording |
| Muhammad Bilal | Input Validation | Unknown IDs, invalid status, blank IDs |
| Muhammad Abbas | Grade Quality | Grade boundaries, mark validation, categories |
| Shujaat Ali | Reporting & Evidence | CSV testing, logs, demonstration |

## 🔒 Security & Scope

- This is an **academic CLI demo**, not a production cloud LMS.
- SHA-256 is used for learning purposes. Production systems should use **Argon2id** or **bcrypt** with proper salting.
- Forecasting is **rule-based**, not machine learning.

---

<div align="center">

**Engineered for reliability. Tested for quality.**

*Academic Software Engineering Project · Group 3*

**Prepared by Sana Ullah**

</div>
