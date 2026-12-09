#!/usr/bin/env python3
"""Набор базовых математических проверок для задач RSA без внешних зависимостей."""

import math


def long_to_bytes(val: int) -> bytes:
    """Переводит целое число в байтовую строку (big-endian)."""
    if val == 0:
        return b"\x00"
    return val.to_bytes((val.bit_length() + 7) // 8, "big")


def iroot(k: int, n: int) -> tuple[int, bool]:
    """Точный целочисленный корень k-й степени из n."""
    if n < 0:
        raise ValueError("n должно быть неотрицательным")
    if n == 0:
        return 0, True
    u = n
    s = n + 1
    while u < s:
        s = u
        t = (k - 1) * s + n // pow(s, k - 1)
        u = t // k
    return s, pow(s, k) == n


def decrypt_with_factors(p: int, q: int, e: int, c: int) -> bytes:
    """Стандартная расшифровка RSA при известных простых множителях p и q."""
    phi = (p - 1) * (q - 1)
    d = pow(e, -1, phi)
    m = pow(c, d, p * q)
    return long_to_bytes(m)


def small_e_check(c: int, e: int) -> bytes | None:
    """Проверка малого e (когда m^e < n и взятие корня даёт исходный текст)."""
    root, exact = iroot(e, c)
    return long_to_bytes(root) if exact else None


def fermat_factor(n: int, max_steps: int = 100_000) -> tuple[int, int] | None:
    """Метод Ферма для близких простых p и q."""
    a = math.isqrt(n)
    if a * a < n:
        a += 1
    for _ in range(max_steps):
        b2 = a * a - n
        b = math.isqrt(b2)
        if b * b == b2:
            return a - b, a + b
        a += 1
    return None


def common_modulus(n: int, e1: int, e2: int, c1: int, c2: int) -> bytes | None:
    """Атака общего модуля при gcd(e1, e2) == 1."""
    if math.gcd(e1, e2) != 1:
        return None
    # Расширенный алгоритм Евклида: s1*e1 + s2*e2 = 1
    s1 = pow(e1, -1, e2)
    s2 = (1 - s1 * e1) // e2
    part1 = pow(c1, s1, n)
    part2 = pow(pow(c2, -1, n), -s2, n) if s2 < 0 else pow(c2, s2, n)
    m = (part1 * part2) % n
    return long_to_bytes(m)


def shared_prime_gcd(n1: int, n2: int) -> int | None:
    """Проверка общего простого множителя между двумя модулями RSA."""
    g = math.gcd(n1, n2)
    return g if 1 < g < min(n1, n2) else None


if __name__ == "__main__":
    # Быстрый самотест на учебном примере (малое e)
    sample_m = int.from_bytes(b"flag{test}", "big")
    sample_c = pow(sample_m, 3)
    print("Small-e check:", small_e_check(sample_c, 3))
