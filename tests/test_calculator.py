# tests/test_calculator.py
"""Модульные тесты для класса Calculator (pytest + параметризация)."""

import pytest

from calculator import Calculator


@pytest.fixture
def calc():
    """Фикстура: новый экземпляр Calculator для каждого теста."""
    return Calculator()


# ========== Позитивные тесты ==========

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 5),
        (-1, -1, -2),
        (0, 0, 0),
        (5, -3, 2),
        (2.5, 1.5, 4.0),
    ],
)
def test_add(calc, a, b, expected):
    assert calc.add(a, b) == expected


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (5, 3, 2),
        (3, 5, -2),
        (0, 0, 0),
        (-4, -6, 2),
        (2.5, 0.5, 2.0),
    ],
)
def test_subtract(calc, a, b, expected):
    assert calc.subtract(a, b) == expected


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (3, 4, 12),
        (-2, 5, -10),
        (-3, -3, 9),
        (0, 100, 0),
        (2.5, 4, 10.0),
    ],
)
def test_multiply(calc, a, b, expected):
    assert calc.multiply(a, b) == expected


@pytest.mark.parametrize(
    "a, b, expected",
    [
        (10, 2, 5.0),
        (9, 3, 3.0),
        (-8, 2, -4.0),
        (7, 2, 3.5),
        (0, 5, 0.0),
    ],
)
def test_divide(calc, a, b, expected):
    assert calc.divide(a, b) == expected


@pytest.mark.parametrize(
    "n, expected",
    [
        (2, True),
        (3, True),
        (5, True),
        (7, True),
        (11, True),
        (13, True),
        (97, True),
        (1, False),
        (0, False),
        (-7, False),
        (4, False),
        (6, False),
        (9, False),
        (15, False),
        (100, False),
    ],
)
def test_is_prime_number(calc, n, expected):
    assert calc.is_prime_number(n) is expected


# ========== Негативные тесты ==========

def test_divide_by_zero(calc):
    """Деление на ноль должно выбрасывать ZeroDivisionError."""
    with pytest.raises(ZeroDivisionError):
        calc.divide(10, 0)


def test_divide_by_zero_message(calc):
    """Проверка текста сообщения об ошибке при делении на ноль."""
    with pytest.raises(ZeroDivisionError, match="Деление на ноль"):
        calc.divide(5, 0)


def test_is_prime_number_float_raises(calc):
    """Передача не-целого числа должна вызывать TypeError."""
    with pytest.raises(TypeError):
        calc.is_prime_number(3.14)


def test_is_prime_number_string_raises(calc):
    """Передача строки должна вызывать TypeError."""
    with pytest.raises(TypeError):
        calc.is_prime_number("7")