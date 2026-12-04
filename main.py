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
    if answer == "": # Empty input -- use default value
        return default
    # Allow both "0.5" and "0,5"
    answer = answer.replace(",", ".")
    return float(answer)

def run_methods(func, a, b, eps):
    """Рахує інтеграл усіма трьома методами та друкує результати."""
    # Dictionary with bounds, we use it for from_dict
    params = {"a": a, "b": b}

    # One list with objects of different classes (polymorphism)
    integrators = [
        RectangleIntegrator.from_dict(func, params),
        TrapezoidIntegrator.from_dict(func, params),
        SimpsonIntegrator.from_dict(func, params),
    ]

    for integrator in integrators:
        print(integrator)

        refined, n_min, error, history = integrator.adaptive_integrate(eps)

        # Print every step of doubling
        for n, value in history:
            print(f" n = {n} : I = {value:.7f}")

        print(
            f" Уточнений результат: {refined:.7f} "
            f"(n_min = {n_min}, похибка ≈ {error:.2e})"
        )
        print()
        
        
def main():
    """Точка входу програми."""
    print("Чисельне інтегрування (прямокутники, трапеції, Сімпсон)")
    print("1 - варіант 5: e^cos(x) на [0; 1], eps = 0.00002")
    print("2 - контрольний приклад: (cos(x) - 1) / x^2 на [0; 1], eps = 0.0001")
    choice = input("Оберіть задачу (1 або 2) [за замовчуванням 1]: ").strip()

    if choice == "2":
        func = control_function
        default_eps = 0.0001
    else:
        func = target_function
        default_eps = 0.00002

    # Input of the bounds and accuracy
    a = ask_number("Введіть ліву межу a", 0.0)
    b = ask_number("Введіть праву межу b", 1.0)
    eps = ask_number("Введіть точність eps", default_eps)

    try:
        print()
        print(f"===== Обчислення з eps = {eps:g} =====")
        print()
        run_methods(func, a, b, eps)

        # Extra research from the lab: the same with eps * 0.1
        new_eps = eps * 0.1
        print(f"===== Обчислення з eps = {new_eps:g} (eps * 10^-1) =====")
        print()
        run_methods(func, a, b, new_eps)
    except ValueError as error:
        print(f"Помилка: {error}")


if __name__ == "__main__":
    main()
