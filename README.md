STUDENT LEARNING MANAGEMENT SYSTEM

Software Quality Engineering Edition

An Object-Oriented Academic Management Platform with Automated Quality Assurance and Exam Readiness Analysis.

⸻

<div align="center">
  __________________________________________________________
   _____ _             _            _     _     __  __ ____  
  / ____| |           | |          | |   | |   |  \/  / ___| 
 | (___ | |_ _   _  __| | ___ _ __ | |_  | |   | \  / |___ \ 
  \___ \| __| | | |/ _` |/ _ \ '_ \| __| | |   | |\/| |___) |
  ____) | |_| |_| | (_| |  __/ | | | |_  | |___| |  | |____/ 
 |_____/ \__|\__,_|\__,_|\___|_| |_|\__| |_____|_|  |_|      
  __________________________________________________________
       STUDENT LEARNING MANAGEMENT SYSTEM
             SOFTWARE QUALITY ENGINEERING
  ----------------------------------------------------------
       ENGINEERED FOR RELIABILITY. TESTED FOR QUALITY.
  __________________________________________________________

PYTHON | OBJECT-ORIENTED PROGRAMMING | SOFTWARE QUALITY | AUTOMATED TESTING

</div>

⸻

PROJECT METRICS

<div align="center">

60	8	5	75%
Regression Tests	SQE Checks	Defect Retests	Attendance Threshold
5	3	2	1
Team Members	Core Testing Tools	Testing Suites	Unified Platform

</div>
<div align="center">
</div>

⸻

TERMINAL IDENTITY

> whoami
Sana Ullah
Software Engineering Student
Software Development | Cybersecurity | Artificial Intelligence
> current_focus
Software Quality Engineering
Object-Oriented Software Architecture
Python Application Development
Automated Testing and Validation
> project
Student Learning Management System

⸻

NAVIGATION

Section	Description
Overview	Project introduction
Core Features	Academic management modules
Exam Readiness	Attendance forecasting engine
Architecture	System design and architecture
Quality Assurance	Automated testing and defect retesting
Technology	Development tools
Installation	Setup and execution
Repository	Source code organization
Team	Contributors and responsibilities

⸻

01. OVERVIEW

The Student Learning Management System (LMS) is a Python-based academic management application developed using Object-Oriented Programming and modular software engineering principles.

The platform provides an integrated environment for managing students, teachers, courses, attendance, academic grades, notifications, and reporting.

Its Software Quality Engineering edition extends the original application through a dedicated component called Exam Readiness Desk.

This extension evaluates student attendance against a 75% eligibility requirement and provides a read-only simulation to forecast the impact of the next class on examination eligibility.

The primary engineering objective is to demonstrate how software construction principles and systematic quality assurance can be integrated into a maintainable academic management application.

Project Objectives

* Develop a modular academic management application.
* Apply core Object-Oriented Programming principles.
* Implement role-based authentication.
* Maintain academic records and course enrollment.
* Automate attendance eligibility evaluation.
* Validate business rules through automated tests.
* Identify and retest software defects.
* Maintain data integrity during attendance forecasting.
* Demonstrate software quality assurance practices.

⸻

02. SYSTEM CAPABILITIES

Academic Management

Module	Functionality
Authentication	Student and teacher login
Student Management	Registration and profile management
Course Management	Course creation and enrollment
Grade Management	Exam, assignment and quiz grades
GPA Calculation	Student academic performance
Attendance	Attendance records and eligibility
Notifications	Inbox and broadcast functionality
Reporting	Academic report card generation
Announcements	Teacher announcement system
Data Export	Grade and attendance CSV exports

Authentication and Access Control

The application provides role-based authentication for students and teachers.

Key functionality includes:

* Student registration.
* Teacher authentication.
* Login and session management.
* Password hashing using SHA-256.
* Input validation.
* Exception-based error handling.

Course Management

The course management module handles academic course operations.

* Course creation.
* Course retrieval.
* Student enrollment.
* Enrollment validation.
* Course management operations.

Grade Management

The grade management module supports multiple academic assessment types.

* Examination grades.
* Assignment grades.
* Quiz grades.
* Grade validation.
* GPA calculation.
* Academic performance summaries.

Attendance Management

The attendance module maintains student attendance records and evaluates eligibility.

* Present and absent records.
* Attendance percentage calculation.
* Student attendance summaries.
* 75% eligibility evaluation.
* Attendance validation.
* CSV attendance export.

⸻

03. EXAM READINESS DESK

Software Quality Engineering Extension

The Exam Readiness Desk is the primary quality-focused extension of the original LMS.

It provides a structured attendance monitoring and forecasting workflow designed to evaluate examination eligibility without unintentionally modifying academic records.

Core Functionality

Feature	Description
Eligibility Board	Displays student attendance status
Attendance Threshold	Evaluates the 75% requirement
Risk Identification	Identifies students below the threshold
Read-only Preview	Simulates a future attendance scenario
Attendance Forecasting	Calculates potential future percentage
Record Validation	Validates attendance operations
Explicit Save	Updates records only after confirmation

Attendance Calculation

The system calculates attendance using the following formula:

Attendance Percentage =
(Present Classes / Total Classes) × 100

Eligibility Rules

Attendance	Status
75% or above	Eligible
Below 75%	At Risk
No attendance records	No Record

Forecasting Demonstration

Consider a student with the following attendance:

Parameter	Current	After Preview
Present Classes	2	3
Total Classes	3	4
Attendance	66.67%	75.00%
Eligibility	At Risk	Eligible

Read-only guarantee:

The preview operation calculates a hypothetical attendance outcome without changing the original attendance record.

The actual record is updated only when the user explicitly selects the save operation.

Live Demonstration Workflow

Step	Operation	Expected Result
1	Open the board using option 1	S02 displays 2/3
2	Select option 2	Start attendance preview
3	Select S02 and enter P	Forecast displays 3/4
4	Open the board again	Original record remains unchanged
5	Select option 3	Explicitly save attendance
6	Open the board again	Record displays 3/4

Additional commands:

* 9 — Reset fictional in-memory demonstration records.
* 0 — Exit the application.

CSV exports are stored in demo_exports/. Resetting the demonstration session does not delete existing CSV exports.

⸻

04. ARCHITECTURE

The application follows a modular Object-Oriented architecture with separate responsibilities for domain models, business services, and user interaction.

Original LMS Architecture

Layer	Responsibility
Models	Academic domain objects
Modules	Business logic and operations
UI	Command-line interaction
Data	JSON-based persistence
Tests	Automated verification

Exam Readiness Architecture

The SQE extension uses a CLI adaptation of the Model–View–ViewModel (MVVM) architectural pattern.

                  USER
                   |
                   v
              CLI VIEW
                   |
                   v
               VIEWMODEL
                   |
                   v
                 MODEL
                   |
           +-------+-------+
           |               |
           v               v
     ATTENDANCE         REPORTING
       SERVICE           SERVICE
           |               |
           +-------+-------+
                   |
                   v
             RESULT / OUTPUT

Architectural Responsibilities

Model

Maintains domain objects and business services.

ViewModel

Prepares attendance board information and coordinates application commands.

View

Handles user input and presents application results.

⸻

05. OBJECT-ORIENTED DESIGN

The project demonstrates the major principles of Object-Oriented Programming.

Principle	Implementation
Classes and Objects	User, Student, Teacher, Course, Grade
Encapsulation	Private attributes and controlled access
Inheritance	Student(User), Teacher(User)
Polymorphism	Grade, AssignmentGrade, ExamGrade, QuizGrade
Composition	CourseManager and ReportGenerator relationships
Abstraction	AuthManager and GradeManager

Grade Polymorphism

The grade module uses specialized grade classes that implement different academic assessment types through a common interface.

             Grade
               |
       +-------+-------+
       |       |       |
       v       v       v
 Assignment   Exam    Quiz
   Grade      Grade   Grade

⸻

06. QUALITY ASSURANCE

Software quality is verified through two separate testing suites.

Original LMS Regression Testing

Test Module	Test Cases
Authentication	13
Course Management	12
Grade Management	16
Attendance Management	11
Notification Management	8
Total	60

The original regression suite contains 60 PyTest test cases.

Software Quality Engineering Testing

The additional SQE extension includes:

Testing Area	Verification
Attendance Eligibility	Exact 75% boundary
No-record State	Missing attendance records
Read-only Simulation	No unintended record changes
Attendance Recording	Present and absent operations
Input Validation	Invalid student IDs and attendance status
Grade Validation	Accepted grade types and mark ranges
Reporting	Readiness and grade summaries
Defect Retesting	Previously identified defects

SQE Test Evidence

Category	Count
Automated SQE Checks	8
Defect Retests	5
Assigned Manual Test Cases	18

The 18 manual cases are assigned testing responsibilities. They are not represented as completed execution results without supporting evidence.

Quality Engineering Practices

* Functional testing.
* Boundary-value analysis.
* Input validation.
* Regression testing.
* Defect reproduction.
* Defect retesting.
* Attendance eligibility verification.
* Data integrity verification.
* Grade range validation.
* CSV reporting verification.

⸻

07. TECHNOLOGY STACK

Technology	Purpose
Python 3.10+	Core application development
PyTest	Original regression testing
Unittest	SQE extension testing
JSON	Data persistence
CSV	Data export
Git	Version control
GitHub	Repository hosting
VS Code / PyCharm	Development environment
Python CLI	User interface

⸻

08. INSTALLATION

Prerequisites

* Python 3.10 or later.
* Git.
* Windows, Linux, or macOS.
* pip package manager.

Clone Repository

git clone https://github.com/YOUR_USERNAME/student-lms.git
cd student-lms

Install Dependencies

pip install -r requirements.txt

Launch Original LMS

python main.py

Launch Exam Readiness Desk

Windows:

py -3 readiness.py

Alternative:

python readiness.py

The Exam Readiness Desk demonstration requires no login or third-party packages.

⸻

09. TEST EXECUTION

Run Original Regression Suite

pytest tests/ -v

Run SQE Automated Checks

py -3 -m unittest discover -s qa -v

Generate Coverage Report

pytest tests/ --cov=src --cov-report=term-missing

The original regression suite and SQE extension suite are independent test execution workflows.

⸻

10. REPOSITORY STRUCTURE

student-lms/
|
+-- src/
|   |
|   +-- models/
|   |   +-- user.py
|   |   +-- student.py
|   |   +-- teacher.py
|   |   +-- course.py
|   |   +-- grade.py
|   |
|   +-- modules/
|   |   +-- auth.py
|   |   +-- course_manager.py
|   |   +-- grade_manager.py
|   |   +-- attendance.py
|   |   +-- report.py
|   |   +-- notification.py
|   |
|   +-- ui/
|       +-- menu.py
|
+-- tests/
|   +-- test_auth.py
|   +-- test_course.py
|   +-- test_grade.py
|   +-- test_attendance.py
|   +-- test_notification.py
|
+-- qa/
|   +-- SQE automated test modules
|
+-- data/
+-- docs/
+-- demo_exports/
|
+-- main.py
+-- readiness.py
+-- requirements.txt
+-- conftest.py
+-- .gitignore
+-- README.md

The repository structure represents the logical organization of the combined project. Actual filenames should match the committed source code.

⸻

11. VERSION CONTROL STRATEGY

The project follows a feature-based Git branching strategy.

main
 |
 +-- dev
      |
      +-- feature/auth
      +-- feature/courses
      +-- feature/grades
      +-- feature/attendance
      +-- feature/notifications
      +-- feature/ui-cli
      +-- feature/exam-readiness

Development Practices

* Feature-based implementation.
* Branch-based development.
* Modular integration.
* Meaningful commit messages.
* Regression verification.
* Defect correction.
* Documentation maintenance.

⸻

12. ERROR HANDLING

The application uses exception handling to maintain operational stability and validate user input.

Exception	Purpose
ValueError	Invalid input and marks outside accepted ranges
KeyError	Missing users or courses
PermissionError	Unauthorized operations
Try / Except	Handling runtime errors in the CLI

Validation is applied throughout the supported business operations.

⸻

13. ENGINEERING TEAM

Group 3 — Software Quality Engineering

Member	Role	Responsibilities
Sana Ullah	Team Lead	Project integration, architecture, course roster and attendance eligibility
Asna Ishtiaq	Attendance Workflow	No-record state, read-only preview and attendance recording
Muhammad Bilal	Input Validation	Unknown IDs, invalid status and blank-ID validation
Muhammad Abbas	Grade Quality	Grade boundaries, mark validation and grade categories
Shujaat Ali	Reporting and Test Evidence	CSV testing, execution logs and test demonstration

⸻

14. SECURITY CONSIDERATIONS

The academic implementation includes SHA-256 password hashing and exception-based validation.

For production environments, password storage should use a dedicated password-hashing algorithm such as Argon2id or bcrypt with appropriate salts and security controls.

The application is an academic CLI demonstration and is not intended to be a production-ready cloud LMS.

⸻

15. PROJECT SCOPE AND LIMITATIONS

The project demonstrates the integration of academic management functionality with systematic Software Quality Engineering practices.

The Exam Readiness Desk uses rule-based calculations rather than machine-learning prediction.

The application uses local data persistence and a command-line interface rather than a production cloud infrastructure.

Its primary focus is software construction, functional correctness, validation, testability, and data integrity.

⸻

16. LICENSE AND ACADEMIC ATTRIBUTION

Academic Software Engineering Project.

Project: Student Learning Management System

Edition: Software Quality Engineering

Group: Group 3

⸻

<div align="center">

STUDENT LEARNING MANAGEMENT SYSTEM

SOFTWARE QUALITY ENGINEERING

Built with Python. Structured with OOP. Verified through Software Testing.

⸻

ENGINEERED FOR RELIABILITY. TESTED FOR QUALITY.

</div>
