# =============================================================
# FILE: src/modules/auth.py
# AUTHOR: Sana Ullah
# DESC: Authentication manager — register, login, session
# =============================================================

import json, os
from src.models.student import Student
from src.models.teacher import Teacher

DATA_FILE = "data/users.json"


def _load() -> dict:
    if not os.path.exists(DATA_FILE):
        return {}
    with open(DATA_FILE) as f:
        return json.load(f)

def _save(data: dict):
    os.makedirs("data", exist_ok=True)
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)


class AuthManager:
    """Handles all user auth operations."""

    def __init__(self):
        self._users        = {}   # user_id -> User object (in-memory)
        self._current_user = None

    # ── register ──────────────────────────────────────────────
    def register_student(self, name: str, email: str, password: str, roll_no: str) -> Student:
        """Register new student — validates all fields."""
        # Validation happens inside User.__init__ (raises ValueError)
        self._check_email_unique(email)
        s = Student(name, email, password, roll_no)
        self._users[s.get_user_id()] = s
        self._persist(s)
        print(f"Student '{name}' registered! ID: {s.get_user_id()}")
        return s

    def register_teacher(self, name: str, email: str, password: str, department: str) -> Teacher:
        """Register new teacher."""
        self._check_email_unique(email)
        t = Teacher(name, email, password, department)
        self._users[t.get_user_id()] = t
        self._persist(t)
        print(f"Teacher '{name}' registered! ID: {t.get_user_id()}")
        return t

    def _check_email_unique(self, email: str):
        for u in self._users.values():
            if u.get_email() == email:
                raise ValueError("Email already registered.")

    def _persist(self, user):
        data = _load()
        data[user.get_user_id()] = user.get_profile()
        _save(data)

    # ── login ─────────────────────────────────────────────────
    def login(self, email: str, password: str, role: str):
        """Login user — returns User object on success."""
        if not email or not password:
            raise ValueError("Email and password are required.")
        for user in self._users.values():
            if user.get_email() == email and user.get_role() == role:
                user.login(email, password)   # raises ValueError on bad pw
                self._current_user = user
                return user
        raise ValueError(f"No {role} found with that email.")

    def logout(self):
        if self._current_user:
            self._current_user.logout()
            self._current_user = None
        else:
            print("No user logged in.")

    # ── session ───────────────────────────────────────────────
    def get_current_user(self):  return self._current_user
    def is_authenticated(self) -> bool:
        return self._current_user is not None and self._current_user.is_logged_in()

    def get_all_students(self) -> list:
        return [u for u in self._users.values() if u.get_role() == "student"]

    def get_all_teachers(self) -> list:
        return [u for u in self._users.values() if u.get_role() == "teacher"]
