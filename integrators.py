"""Модуль реалізації класів чисельного інтегрування."""


class BaseIntegrator:
    """Базовий клас для чисельного обчислення визначених інтегралів."""

    order = 1
    method_name = "Базовий метод"

    def __init__(self, func, a, b):
        """Ініціалізує підінтегральну функцію та межі інтегрування."""
        BaseIntegrator.validate_bounds(a, b)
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
        raise NotImplementedError

    def adaptive_integrate(self, eps=1e-4, initial_n=2):
        """Знаходить інтеграл із заданою точністю eps за правилом Рунге."""
        # n must be even and positive
        if initial_n < 2 or initial_n % 2 != 0:
            raise ValueError("Початкове n має бути парним і не меншим за 2.")

        # Divider from the Runge rule: 2^p - 1
        divider = 2 ** self.order - 1
        n = initial_n
        value_h = self.integrate(n)
        # List of (n, value) pairs
        history = [(n, value_h)]

        # limit for max value n
        max_n = 10**7

        while True:
            #error це похибка
            # Compute the integral on the grid with doubled n
            value_h2 = self.integrate(2 * n)
            history.append((2 * n, value_h2))
            # Runge error estimation
            error = abs(value_h2 - value_h) / divider
            
            if error <= eps:
                break # Stop when the result is small enough
            
            if 2 * n >= max_n:
                break   # Stop if n becomes too big

            n = 2 * n
            value_h = value_h2
            
        refined = value_h2 + (value_h2 - value_h) / divider

        n_min = 2 * n
        return refined, n_min, error, history

    def __str__(self):
        """Повертає рядкове представлення об'єкта інтегратора."""
        return (
            f"{self.method_name} на відрізку [{self.a}; {self.b}] "
            f"(порядок точності O(h^{self.order}))"
        )


class RectangleIntegrator(BaseIntegrator):
    """Обчислення інтеграла складеною формулою середніх прямокутників."""

    order = 2
    method_name = "Формула прямокутників"

    def __init__(self, func, a, b):
        super().__init__(func, a, b) # Call the constructor of the parent class

    def integrate(self, n):
        h = (self.b - self.a) / n # Step of the grid

        total = 0.0
        for i in range(n):
            # Middle point of the i-th small segment
            x_mid = self.a + i*h + h/2
            total = total + self.func(x_mid)

        return h * total


class TrapezoidIntegrator(BaseIntegrator):
    """Обчислення інтеграла складеною формулою трапецій."""

    order = 2
    method_name = "Формула трапецій"

    def __init__(self, func, a, b):
        super().__init__(func, a, b)

    def integrate(self, n):
        h = (self.b - self.a) / n
        total = (self.func(self.a) + self.func(self.b)) / 2
        # Add all inner points x1 ... x(n-1)
        for i in range(1, n):
            x = self.a + i * h
            total = total + self.func(x)

        return h * total


class SimpsonIntegrator(BaseIntegrator):
    """Обчислення інтеграла складеною формулою Сімпсона."""

    order = 4
    method_name = "Формула Сімпсона"

    def __init__(self, func, a, b):
        super().__init__(func, a, b)

    def integrate(self, n):
        # Simpson formula works only with an even number of segments
        if n % 2 != 0:
            raise ValueError("Для формули Сімпсона n має бути парним.")
        
        h = (self.b - self.a) / n

        # End points have coefficient 1
        total = self.func(self.a) + self.func(self.b)

        for i in range(1, n):
            x = self.a + i * h
            if i % 2 == 1:
                # Odd index -- coefficient 4
                total = total + 4 * self.func(x)
            else:
                # if index even, that coefficient 2
                total = total + 2 * self.func(x)
                
        return h / 3 * total