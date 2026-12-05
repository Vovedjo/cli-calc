# Получение аргументов, валидация ввода, вывод результата и ошибок
import sys
import traceback
import math

from cli_calc.calculator import calc
from cli_calc.exceptions import *

ALIASES = {"mul": "multiply", "div": "divide", "pow": "power", "sub": "subtract"}


def convert(item: str) -> int | float:
    """Функция конвертирования строки в численные типы"""
    try:
        item = int(item)
        return item
    except ValueError:
        pass
    try:
        item = float(item)
        return item
    except ValueError:
        raise IncorrectNumber(f"Некорректное число: {item}") from None


def format_result(number: int | float) -> str:
    """Функция форматирования в строку"""

    if isinstance(number, float) and number.is_integer():
        return str(int(number))
    return f"{number:.6f}".rstrip("0").rstrip(".")


def parse_arguments(operation: str, *raw_operands: list[str, str]):
    """Функция парсера операции и операндов"""

    operation = ALIASES.get(operation, operation)
    converted = [convert(x) for x in raw_operands]
    return operation, converted


def validate_result(value):
    """Проверяет результат и возвращает его же, либо бросает CalcError."""
    if isinstance(value, complex):
        raise CalcError(
            "Результат не является вещественным числом (например, корень из отрицательного)"
        )
    if isinstance(value, bool):
        raise CalcError("Логические значения не поддерживаются")
    if not isinstance(value, (int, float)):
        raise CalcError(f"Неподдерживаемый тип результата: {type(value).__name__}")

    if isinstance(value, float) and not math.isfinite(value):
        if math.isnan(value):
            raise CalcError("Результат не определён (NaN)")
        raise CalcError("Результат — бесконечность (переполнение)")

    return value


def main() -> None:
    """Главная функция"""
    try:
        if not sys.argv[:1]:
            raise InputError("Недостаточно аргументов для сложения")

        operation, operands = parse_arguments(*sys.argv[1:])

        result = calc(operation, operands)

        if abs(result) > 10**9:
            print(
                'Предупреждение: "Результат может быть слишком большим"',
                file=sys.stderr,
            )

        result = format_result(validate_result(result))

        print(result)

    except CalcError as e:
        print(f'Ошибка: "{e}"', file=sys.stderr)
        sys.exit(1)

    except Exception as e:  # noqa: BLE001
        print(f"Непредвиденная ошибка: {type(e).__name__}: {e}", file=sys.stderr)
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
