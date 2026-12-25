"""Модуль аутентификации пользователей."""

import hashlib
from typing import Dict

_users: Dict[str, str] = {}


def _hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


def register(email: str, password: str) -> bool:
    if "@" not in email:
        raise ValueError("Некорректный email")
    if not password.strip():
        raise ValueError("Пароль не может состоять только из пробелов")
    if len(password) < 8:
        raise ValueError("Пароль должен содержать минимум 8 символов")
    if email in _users:
        raise ValueError("Пользователь с таким email уже существует")

    _users[email] = _hash_password(password)
    return True


def login(email: str, password: str) -> bool:
    if email not in _users:
        return False

    return _users[email] == _hash_password(password)


def reset_users() -> None:
    _users.clear()
