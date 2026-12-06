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

>>> assert sys.version_info >= (3, 9), \
'Python has an is invalid version; expected: `3.9` or newer.'

>>> from inspect import isfunction
>>> assert isfunction(isnumeric), \
'isnumeric must be a function'

>>> isnumeric()
Traceback (most recent call last):
TypeError: At least one argument is required

>>> isnumeric(1)
True
>>> isnumeric(1.0)
True
>>> isnumeric('one')
False
>>> isnumeric(True)
False

>>> isnumeric(1, 1.0)
True
>>> isnumeric(1,  1.0, 'one')
False

>>> isnumeric(a=1)
True
>>> isnumeric(a=1.0)
True
>>> isnumeric(a='one')
False
>>> isnumeric(a=True)
False

>>> isnumeric(a=1, b=1.0)
True
>>> isnumeric(a=1,  b=1.0, c='one')
False
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
isnumeric: Callable[[tuple[int|float], dict[str,int|float]], bool|Exception]

# endregion

# Treść zadania
# 0. Zwróć uwagę, że to zadanie jest bardzo podobne do poprzedniego,
#    ale to nie jest identyczne
# 1. Zmodyfikuj funkcję `isnumeric()`
# 2. Funkcja powinna przyjmować dowolną liczbę argumentów pozycyjnych i nazwanych (keyword)
# 3. Jeżeli nie podano argumentów, podnieś wyjątek TypeError z wiadomością:
#    'At least one argument is required'
# 4. Podawane argumenty mogą być dowolnego typu,
#    przykład: int, float, bool, None, tuple, list, set, dict
# 5. Zwróć `True` jeżeli wszystkie argumenty są tylko numeryczne
#    to jest: `int` lub `float`
# 6. Zwróć `False` jeżeli którykolwiek argument jest innego typu
# 7. Porównaj użycie `type()` i `isinstance()`
# 8. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `isinstance(obj, type1|type2)`
# - `type(obj)`
# - `dict.values()`
# - `tuple() += tuple()`
# - `raise TypeError('error message')`
# endregion

# Oczekiwany wynik
# >>> isnumeric()
# Traceback (most recent call last):
# TypeError: At least one argument is required
#
# >>> isnumeric(1)
# True
# >>> isnumeric(1.0)
# True
# >>> isnumeric('one')
# False
# >>> isnumeric(True)
# False
#
# >>> isnumeric(1, 1.0)
# True
# >>> isnumeric(1,  1.0, 'one')
# False
#
# >>> isnumeric(a=1)
# True
# >>> isnumeric(a=1.0)
# True
# >>> isnumeric(a='one')
# False
# >>> isnumeric(a=True)
# False
#
# >>> isnumeric(a=1, b=1.0)
# True
# >>> isnumeric(a=1,  b=1.0, c='one')
# False

# Twoje rozwiązanie
def isnumeric(*args, **kwargs):
    ...

# Run Doctests
run_doctests(verbose=True)