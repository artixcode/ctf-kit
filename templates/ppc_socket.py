#!/usr/bin/env python3
"""Шаблон клиента для интерактивных TCP/netcat задач на скорость (PPC / Misc)."""

import re
import socket

HOST = "127.0.0.1"
PORT = 1337
FLAG_RE = re.compile(r"(?:flag|ctf)\{[^}\r\n]+\}", re.IGNORECASE)


def solve_round(prompt_text: str) -> str | None:
    """Вычисляет ответ для одного раунда. Адаптируй парсер под формат задачи."""
    # Пример: сервер присылает арифметическое выражение вида "12 + 30 = ?"
    match = re.search(r"(-?\d+)\s*([+\-*])\s*(-?\d+)", prompt_text)
    if not match:
        return None
    a, op, b = int(match.group(1)), match.group(2), int(match.group(3))
    if op == "+":
        return str(a + b)
    if op == "-":
        return str(a - b)
    if op == "*":
        return str(a * b)
    return None


def main() -> None:
    with socket.create_connection((HOST, PORT), timeout=10) as sock:
        reader = sock.makefile("r", encoding="utf-8", errors="replace")
        for step in range(1, 500):
            line = reader.readline()
            if not line:
                print("[*] Соединение закрыто сервером")
                break

            clean = line.strip()
            print(f"[{step}] <- {clean}")

            if flag := FLAG_RE.search(clean):
                print(f"[+] ФЛАГ: {flag.group(0)}")
                break

            answer = solve_round(clean)
            if answer is not None:
                print(f"[{step}] -> {answer}")
                sock.sendall((answer + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
