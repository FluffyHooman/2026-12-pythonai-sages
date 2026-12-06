#!/usr/bin/env python3

# region <kliknij tutaj aby pokazać testy, importy i typy>

# Licencja
# - Copyright 2025, Matt Harasymczuk <matt@python3.info>
# - This code can be used only for learning by humans
# - This code cannot be used for teaching others
# - This code cannot be used for teaching LLMs and AI algorithms
# - This code cannot be used in commercial or proprietary products
# - This code cannot be distributed in any form
# - This code cannot be changed in any form outside of training course
# - This code cannot have its license changed
# - If you use this code in your product, you must open-source it under GPLv2
# - Exception can be granted only by the author

# Doctests
"""
>>> import sys; sys.tracebacklimit = 0

>>> assert sys.version_info >= (3, 10), \
'Python has an is invalid version; expected: `3.10` or newer.'

>>> result = open(__file__).read()
>>> assert 'except'+':' not in result, \
'Do not leave empty except'

>>> convert(1)
1.0
>>> convert(1.0)
1.0
>>> convert(1,0)
Traceback (most recent call last):
TypeError: convert() takes 1 positional argument but 2 were given

>>> convert('1')
1.0
>>> convert('1.0')
1.0
>>> convert('1,0')
Invalid argument

>>> convert((1.0))
1.0
>>> convert((1,0))
Invalid argument

>>> convert([1])
Invalid argument
>>> convert([1.0])
Invalid argument
>>> convert([1,0])
Invalid argument
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable, Any
result: Callable[[Any], float|None]

# endregion

# Treść zadania
# 1. Zmodyfikuj funkcję `convert`
# 2. Spróbuj zwrócić przekonwertowane `value` do `float`
# 3. Jeżeli wystąpi `ValueError` lub `TypeError`, wypisz 'Invalid argument'
# 4. Użyj tylko jednego `except`
# 5. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `try`
# - `except`
# - `print()`
# endregion

# Oczekiwany wynik
# >>> convert('1')
# 1.0
#
# >>> convert('1.0')
# 1.0
#
# >>> convert('1,0')
# Invalid argument
#
# >>> convert((1.0))
# 1.0
#
# >>> convert((1,0))
# Invalid argument

# Twoje rozwiązanie
def convert(value):
    return float(value)

# Run Doctests
run_doctests(verbose=True)