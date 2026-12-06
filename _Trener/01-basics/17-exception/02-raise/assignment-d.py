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

>>> result(18)

>>> result(17.9999)
Traceback (most recent call last):
PermissionError

>>> result(-1)
Traceback (most recent call last):
ValueError

>>> result('one')
Traceback (most recent call last):
TypeError

>>> result(True)
Traceback (most recent call last):
TypeError
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
result: Callable[[int|float], Exception]

# endregion

# Treść zadania
# 1. Sprawdź poprawność wartości przekazanej do funkcji `result`
# 2. Podnieś wyjątek `TypeError` jeżeli `age` nie jest `int` lub `float`
# 3. Podnieś wyjątek `ValueError` jeżeli `age` nie jest pomiędzy od 0 do 135
# 4. Podnieś wyjątek `PermissionError` jeżeli `age` jest mniejsza niż 18
# 5. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `not ... <= x < ...`
# - `type(x) in (int,float)`
# - `raise`
# - `if`
# endregion

# Oczekiwany wynik
# >>> result(18)
#
# >>> result(17.9999)
# Traceback (most recent call last):
# PermissionError
#
# >>> result(-1)
# Traceback (most recent call last):
# ValueError
#
# >>> result('one')
# Traceback (most recent call last):
# TypeError

# Twoje rozwiązanie
def result(age):
    ...

# Run Doctests
run_doctests(verbose=True)