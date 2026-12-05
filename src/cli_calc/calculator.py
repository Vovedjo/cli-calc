# Математические вычисления

import math

from cli_calc.exceptions import *


def add(x: int | float, y: int | float) -> int | float:
    return x + y


def subtract(x: int | float, y: int | float) -> int | float:
    return x - y


def multiply(x: int | float, y: int | float) -> int | float:
    return x * y


def divide(x: int | float, y: int | float) -> float:
    if y == 0:
        raise DivisionByZeroIsNotPossible("Деление на ноль невозможно")
    return x / y


def sqrt(x: int | float) -> float:
    if x < 0:
        raise ExtractTheRootOfANegativeNumber(
            "Нельзя извлечь корень из отрицательного числа"
        )
    return math.sqrt(x)


def power(x: int | float, y: int | float) -> int | float:
    return pow(x, y)


OPERATIONS = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide,
    "sqrt": sqrt,
    "power": power,
}


def calc(operation: str, operands: list):
    """Вычислительная функция"""

    try:
        result = OPERATIONS[operation](*operands)

        return result
    except ValueError:
        raise ThereAreNotEnoughArgumentsForAddition(
            "Недостаточно аргументов для сложения"
        ) from None
