#!/usr/bin/env python3
"""Базовый шаблон HTTP-клиента для Web CTF задач (requests + поиск флага)."""

import re
import sys

try:
    import requests
except ImportError:
    print("Установи библиотеку: pip install requests")
    sys.exit(1)

BASE_URL = "http://127.0.0.1:8080"
FLAG_RE = re.compile(r"(?:flag|ctf)\{[^}\r\n]+\}", re.IGNORECASE)


def find_flag(text: str) -> str | None:
    """Ищет подстроку флага в ответе сервера."""
    match = FLAG_RE.search(text)
    return match.group(0) if match else None


def main() -> None:
    session = requests.Session()
    session.headers.update({"User-Agent": "CTF-Kit/1.0"})

    # Пример 1: проверка базового GET-запроса и заголовков
    resp = session.get(f"{BASE_URL}/", timeout=5)
    print(f"[GET /] status={resp.status_code}, len={len(resp.text)}")
    if flag := find_flag(resp.text):
        print(f"[+] Флаг найден в теле ответа: {flag}")
        return

    # Пример 2: проверка набора маршрутов или идентификаторов (IDOR / эндпоинты)
    candidates = ["robots.txt", "health", "api/status"]
    for item in candidates:
        r = session.get(f"{BASE_URL}/{item}", timeout=5)
        print(f"  /{item} -> {r.status_code} ({len(r.text)} bytes)")
        if flag := find_flag(r.text):
            print(f"[+] Флаг найден в /{item}: {flag}")
            break


if __name__ == "__main__":
    main()
