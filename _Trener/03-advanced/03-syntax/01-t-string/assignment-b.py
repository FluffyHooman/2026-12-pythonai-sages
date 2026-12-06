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

>>> assert sys.version_info >= (3, 14), \
'Python has an is invalid version; expected: `3.14` or newer.'

>>> assert 'result' in globals(), \
'Function `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Function `result` has an invalid value; assign result of your program to it.'

>>> assert callable(result), \
'Function `result` has an invalid type; expected: `callable`.'

>>> result(t'Hello')
True

>>> result('Hello')
Traceback (most recent call last):
TypeError: Expected a Template instance

>>> result(f'Hello')
Traceback (most recent call last):
TypeError: Expected a Template instance

>>> result(r'Hello')
Traceback (most recent call last):
TypeError: Expected a Template instance
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from string.templatelib import Template
from typing import Callable
result: Callable[[Template|str], None|bool]

# endregion

# Treść zadania
# 1. Stwórz funkcję `result`, która sprawdza czy argument jest t-stringowym Template
# 2. Jeśli nie, rzuć `TypeError` z komunikatem 'Expected
# 3. Jeśli tak, zwróć `True`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> result(t'Hello')
# True
#
# >>> result('Hello')
# Traceback (most recent call last):
# TypeError: Expected a Template instance
#
# >>> result(f'Hello')
# Traceback (most recent call last):
# TypeError: Expected a Template instance
#
# >>> result(r'Hello')
# Traceback (most recent call last):
# TypeError: Expected a Template instance

# Twoje rozwiązanie
def result(x):
    ...

# Run Doctests
run_doctests(verbose=True)