# calculator.py
"""Класс Calculator с бизнес-логикой для unit-тестирования."""


class Calculator:
    """Калькулятор с базовыми арифметическими операциями."""

    def add(self, a, b):
        """Возвращает сумму двух чисел."""
        return a + b

    def subtract(self, a, b):
        """Возвращает разность двух чисел."""
        return a - b

    def multiply(self, a, b):
        """Возвращает произведение двух чисел."""
        return a * b

    def divide(self, a, b):
        """Возвращает частное от деления a на b.

        Raises:
            ZeroDivisionError: если b == 0.
        """
        if b == 0:
            raise ZeroDivisionError("Деление на ноль недопустимо")
        return a / b

    def is_prime_number(self, n):
        """Проверяет, является ли число n простым.

        Raises:
            TypeError: если n не является целым числом.
        """
        if not isinstance(n, int):
            raise TypeError("Число должно быть целым")
        if n < 2:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False
        i = 3
        while i * i <= n:
            if n % i == 0:
                return False
            i += 2
        return True