# =============================================================
# FILE: src/models/user.py
# AUTHOR: Sana Ullah
# DESC: Base User class – Encapsulation, foundation for inheritance
# =============================================================

import hashlib, uuid
from datetime import datetime


class User:
    """Base class for all users. Demonstrates Encapsulation."""

    def __init__(self, name: str, email: str, password: str, role: str):
        if not name.strip():
            raise ValueError("Name cannot be empty.")
        if "@" not in email:
            raise ValueError("Invalid email format.")
        if len(password) < 6:
            raise ValueError("Password must be at least 6 characters.")

        self._user_id   = str(uuid.uuid4())[:8]
        self._name      = name.strip()
        self._email     = email.strip()
        self._password  = self._hash_password(password)
        self._role      = role
        self._created   = datetime.now().strftime("%Y-%m-%d")
        self._logged_in = False

    # ── helpers ───────────────────────────────────────────────
    def _hash_password(self, pw: str) -> str:
        return hashlib.sha256(pw.encode()).hexdigest()

    # ── auth ──────────────────────────────────────────────────
    def login(self, email: str, password: str) -> bool:
        if self._email == email and self._password == self._hash_password(password):
            self._logged_in = True
            print(f"Welcome, {self._name}! [{self._role.upper()}]")
            return True
        raise ValueError("Invalid email or password.")

    def logout(self):
        self._logged_in = False
        print(f"{self._name} logged out.")

    def change_password(self, old_pw: str, new_pw: str) -> bool:
        if self._hash_password(old_pw) != self._password:
            raise ValueError("Old password is incorrect.")
        if len(new_pw) < 6:
            raise ValueError("New password must be at least 6 characters.")
        self._password = self._hash_password(new_pw)
        return True

    # ── getters ───────────────────────────────────────────────
    def get_user_id(self)  -> str:  return self._user_id
    def get_name(self)     -> str:  return self._name
    def get_email(self)    -> str:  return self._email
    def get_role(self)     -> str:  return self._role
    def is_logged_in(self) -> bool: return self._logged_in

    def get_profile(self) -> dict:
        return {"user_id": self._user_id, "name": self._name,
                "email": self._email, "role": self._role,
                "created": self._created}

    def set_name(self, name: str):
        if not name.strip(): raise ValueError("Name cannot be empty.")
        self._name = name.strip()

    def __str__(self):
        return f"[{self._role.upper()}] {self._name} ({self._email})"

    def __repr__(self):
        return f"User(id={self._user_id}, role={self._role})"
