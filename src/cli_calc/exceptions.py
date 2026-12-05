# Пользовательские исключения


class CalcError(Exception):
    """Базовый класс исключения программы"""


"""ОШИБКИ ВВОДА"""


class InputError(CalcError):
    """Базовый класс исключения ошибок ввода"""


class ThereAreNotEnoughArgumentsForAddition(InputError):
    """Класс исклчения недостаточного количества аргументов"""


class IncorrectNumber(InputError):
    """Класс исключения при некорректном числе"""


class UnknownOperation(InputError):
    """Класс исключения незвестной операции"""


"""ОШИБКИ И ПРЕДУПРЕЖДЕНИЯ ПРИ МАТЕМАТИЕЧСКИХ ОПЕРАЦИЯХ"""


class MathError(CalcError):
    """Базовый класс исключения математических ошибок"""


class DivisionByZeroIsNotPossible(MathError):
    """Класс исключения деления на ноль"""


class ExtractTheRootOfANegativeNumber(MathError):
    """Класс исключения при извлечении корня из отрицательного числа"""
