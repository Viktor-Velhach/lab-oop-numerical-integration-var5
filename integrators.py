"""Модуль реалізації класів чисельного інтегрування."""


class BaseIntegrator:
    """Базовий клас для чисельного обчислення визначених інтегралів."""

    order = 1
    method_name = "Базовий метод"

    def __init__(self, func, a, b):
        """Ініціалізує підінтегральну функцію та межі інтегрування."""
        # Check the bounds before saving them
        BaseIntegrator.validate_bounds(a, b)
        # Instance attributes: different for every object
        self.func = func
        self.a = a
        self.b = b

    @classmethod
    def from_dict(cls, func, params):
        """Альтернативний конструктор для створення інтегратора зі словника."""
        # params is a dictionary like {"a": 0.0, "b": 1.0}
        a = params["a"]
        b = params["b"]
        # cls is the class that called this method (Rectangle, Trapezoid...)
        return cls(func, a, b)

    @staticmethod
    def validate_bounds(a, b):
        """Перевіряє коректність меж інтегрування."""
        # The left bound must be smaller than the right one
        if a >= b:
            raise ValueError("Ліва межа має бути меншою за праву (a < b).")
        return True

    def integrate(self, n):
        """Обчислює наближене значення інтеграла для n розбиттів."""
        # Child classes must write their own version of this method
        raise NotImplementedError

    def adaptive_integrate(self, eps=1e-4, initial_n=2):
        """Знаходить інтеграл із заданою точністю eps за правилом Рунге."""
        pass

    def __str__(self):
        """Повертає рядкове представлення об'єкта інтегратора."""
        pass


class RectangleIntegrator(BaseIntegrator):
    """Обчислення інтеграла складеною формулою середніх прямокутників."""

    order = None
    method_name = "Формула прямокутників"

    def __init__(self, func, a, b):
        pass

    def integrate(self, n):
        pass


class TrapezoidIntegrator(BaseIntegrator):
    """Обчислення інтеграла складеною формулою трапецій."""

    order = None
    method_name = "Формула трапецій"

    def __init__(self, func, a, b):
        pass

    def integrate(self, n):
        pass


class SimpsonIntegrator(BaseIntegrator):
    """Обчислення інтеграла складеною формулою Сімпсона."""

    order = None
    method_name = "Формула Сімпсона"

    def __init__(self, func, a, b):
        pass

    def integrate(self, n):
        pass
