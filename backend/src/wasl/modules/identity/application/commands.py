from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class LoginCommand:
    email: str
    password: str


@dataclass(frozen=True)
class RegisterArchitectCommand:
    email: str
    name: str
    password: str
    role: str = "architect"
