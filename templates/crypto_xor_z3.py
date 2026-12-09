#!/usr/bin/env python3
"""Шаблон подбора XOR-ключа и заготовка под Z3-солвер."""

from itertools import cycle


def xor_bytes(data: bytes, key: bytes) -> bytes:
    """Повторяющийся по длине ключа XOR."""
    return bytes(b ^ k for b, k in zip(data, cycle(key)))


def brute_single_byte_xor(cipher: bytes, crib: bytes = b"flag{") -> list[tuple[int, bytes]]:
    """Перебор всех 256 однобайтовых ключей с фильтром по известному префиксу."""
    results = []
    for key in range(256):
        plain = bytes(b ^ key for b in cipher)
        if crib.lower() in plain.lower():
            results.append((key, plain))
    return results


def z3_example_solver() -> None:
    """Пример каркаса Z3-солвера для задач Reverse / Crypto."""
    try:
        from z3 import BitVec, Solver, sat
    except ImportError:
        print("Для Z3 установи библиотеку: pip install z3-solver")
        return

    length = 10
    chars = [BitVec(f"c_{i}", 8) for i in range(length)]
    solver = Solver()

    # Ограничение на печатные ASCII-символы
    for ch in chars:
        solver.add(ch >= 0x20, ch <= 0x7E)

    # Известный префикс флага: flag{
    for i, expected in enumerate(b"flag{"):
        solver.add(chars[i] == expected)
    solver.add(chars[-1] == ord("}"))

    # Пример целевых уравнений (замени на условия из Ghidra/кода)
    solver.add((chars[5] ^ 0x10) == ord("t"))
    solver.add((chars[6] + 1) == ord("f"))
    solver.add(chars[7] == ord("s"))
    solver.add(chars[8] == ord("t"))

    if solver.check() == sat:
        model = solver.model()
        solved = bytes(model[ch].as_long() for ch in chars)
        print("Z3 solution:", solved.decode("ascii", errors="replace"))
    else:
        print("UNSAT: проверь корректность ограничений")


if __name__ == "__main__":
    sample = xor_bytes(b"flag{xor_ok}", b"\x2a")
    print("Single-byte XOR hits:", brute_single_byte_xor(sample))
    z3_example_solver()
