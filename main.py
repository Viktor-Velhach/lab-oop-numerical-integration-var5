"""Головний модуль запуску чисельного інтегрування."""

import math

from integrators import (
    RectangleIntegrator,
    SimpsonIntegrator,
    TrapezoidIntegrator,
)


def target_function(x):
    """Підінтегральна функція згідно з індивідуальним варіантом."""
    return math.exp(math.cos(x))

def control_function(x):
    """Контрольний приклад: (cos(x) - 1) / x^2."""
    # At x = 0 we have 0/0, so we return the limit value -0.5
    if abs(x) <= 1e-8:
        return -0.5
    return (math.cos(x) - 1) / x**2


def ask_number(text, default):
    """Просить користувача ввести число; Enter залишає значення за замовчуванням."""
    answer = input(f"{text} [за замовчуванням {default}]: ").strip()
    # Empty input -> use default value
    if answer == "":
        return default
    # Allow both "0.5" and "0,5"
    answer = answer.replace(",", ".")
    return float(answer)

def main():
    """Точка входу програми."""
    pass


if __name__ == "__main__":
    main()
