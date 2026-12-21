EDULYTICS

Student Learning Management System

Software Quality Engineering Edition

Engineering Academic Excellence Through Software Quality.

⸻

PYTHON 3.10+ · OBJECT-ORIENTED DESIGN · SOFTWARE QUALITY ENGINEERING · AUTOMATED TESTING

Overview · Architecture · Features · Quality Assurance · Installation · Team

⸻

01. Overview

EDULYTICS is an object-oriented academic management platform engineered to manage student information and academic operations through a modular Python architecture.

The platform integrates student and teacher authentication, course enrollment, attendance management, academic grading, notifications, and reporting into a unified command-line application.

Its Software Quality Engineering edition introduces the Exam Readiness Desk — a dedicated quality-assurance extension that evaluates attendance eligibility and simulates future attendance scenarios without modifying persistent academic records.

The project demonstrates the application of software construction principles, modular engineering, validation strategies, automated testing, regression analysis, and maintainable system architecture.

02. Engineering Objectives

Dimension	Implementation
Application Design	Object-Oriented Programming
Architecture	Modular Service-Based Design
Interface	Python Command-Line Interface
Data Management	JSON Persistence
Quality Assurance	PyTest and Unittest
Version Control	Git and GitHub
Academic Analytics	Attendance and Grade Reporting
Eligibility Analysis	75% Attendance Rule

03. System Capabilities

Academic Management

* Role-based authentication for students and teachers.
* Student registration and profile management.
* Course creation and enrollment.
* Examination, assignment, and quiz grade management.
* GPA calculation.
* Attendance recording and eligibility assessment.
* Academic report card generation.
* Notification inbox and teacher broadcasts.
* Teacher announcements.
* CSV export for academic records.

Exam Readiness Desk

An integrated Software Quality Engineering extension for attendance eligibility analysis.

Eligibility Evaluation

The system evaluates student attendance against a configurable academic requirement currently set to 75%.

Read-only Forecasting

The system simulates the impact of the next class on attendance eligibility without modifying the original attendance record.

Boundary Validation

The system verifies the exact eligibility threshold and handles invalid inputs and missing attendance records.

Forecasting Scenario

Parameter	Current	Simulated
Present	2	3
Total	3	4
Percentage	66.67%	75.00%
Status	At Risk	Eligible

The simulation is non-destructive. Actual attendance records are changed only through an explicit save operation.

04. Architecture

Core Application

The original platform follows a modular object-oriented architecture with separate model, service, and interface responsibilities.

Quality Engineering Extension

The Exam Readiness Desk uses a CLI adaptation of Model–View–ViewModel (MVVM).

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
       +------+------+
       |             |
       v             v
 Attendance       Reporting
  Services         Services
       |             |
       +------+------+
              |
              v
       RESULT / OUTPUT

Object-Oriented Design

Principle	Application
Encapsulation	Controlled access to object attributes
Inheritance	Student and Teacher extend User
Polymorphism	Specialized grade implementations
Abstraction	Service managers encapsulate business logic
Composition	Reporting and course management relationships

05. Quality Assurance

Software quality is evaluated through two distinct test suites.

Original LMS Regression Suite

Module	Test Cases
Authentication	13
Courses	12
Grades	16
Attendance	11
Notifications	8
Total	60

SQE Extension

Category	Verification
Automated SQE Checks	8
Defect Retests	5
Assigned Manual Cases	18
Attendance Boundary	75% threshold
Read-only Simulation	No unintended record modification

The 18 manual cases represent assigned test coverage and should not be interpreted as executed tests without corresponding evidence.

Quality Validation Areas

* Functional testing.
* Boundary-value analysis.
* Input validation.
* Regression testing.
* Defect reproduction and retesting.
* Attendance eligibility verification.
* Data integrity verification.
* Grade validation.
* Reporting verification.

06. Technology Stack

Technology	Engineering Purpose
Python 3.10+	Application development
PyTest	Regression testing
Unittest	SQE extension testing
JSON	Data persistence
CSV	Data exports
Git	Source control
GitHub	Repository hosting
VS Code / PyCharm	Development environment

07. Installation

Prerequisites

* Python 3.10 or later.
* Git.
* Windows, Linux, or macOS.

Repository Setup

git clone https://github.com/YOUR_USERNAME/student-lms.git
cd student-lms

Install Dependencies

pip install -r requirements.txt

Launch Application

python main.py

Launch Exam Readiness Desk

py -3 readiness.py

The readiness demonstration requires no login or third-party packages.

08. Testing Commands

Original Regression Suite

pytest tests -v

SQE Automated Checks

py -3 -m unittest discover -s qa -v

Coverage Analysis

pytest tests --cov=src --cov-report=term-missing

09. Repository Structure

student-lms/
│
├── src/
│   ├── models/
│   ├── modules/
│   └── ui/
│
├── tests/
│   ├── test_auth.py
│   ├── test_course.py
│   ├── test_grade.py
│   ├── test_attendance.py
│   └── test_notification.py
│
├── qa/
│   └── SQE test modules
│
├── data/
├── docs/
├── demo_exports/
│
├── main.py
├── readiness.py
├── requirements.txt
├── conftest.py
└── README.md

10. Version Control Strategy

The development workflow follows feature-based Git branching.

main
 └── dev
      ├── feature/auth
      ├── feature/courses
      ├── feature/grades
      ├── feature/attendance
      ├── feature/notifications
      ├── feature/ui-cli
      └── feature/exam-readiness

Development activities include modular implementation, feature integration, regression verification, defect correction, and documentation.

11. Engineering Team

Group 3 — Software Quality Engineering

Member	Responsibility
Sana Ullah	Team Lead and Project Integration
Asna Ishtiaq	Attendance Workflow and Validation
Muhammad Bilal	Input Validation and Defect Testing
Muhammad Abbas	Grade Quality and Boundary Testing
Shujaat Ali	Reporting and Test Evidence

12. Security Considerations

The academic baseline implements SHA-256 password hashing and exception-based validation.

For production deployment, authentication should use a dedicated password-hashing scheme such as Argon2id or bcrypt with appropriate salts and security controls.

The current implementation is an academic CLI demonstration and is not intended to be treated as a production-ready cloud service.

13. Project Scope

EDULYTICS demonstrates how academic management functionality can be combined with software quality engineering principles.

Its primary contribution is the integration of a non-destructive attendance forecasting workflow with explicit eligibility validation and testable business rules.

The system is designed for academic demonstration, software construction learning, and quality assurance evaluation.

⸻

EDULYTICS

Designed with Engineering Principles. Validated Through Software Quality.

Group 3 | Software Quality Engineering
