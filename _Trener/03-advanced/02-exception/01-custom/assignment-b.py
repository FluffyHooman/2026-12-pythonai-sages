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

>>> from inspect import isclass

>>> isclass(NegativeKelvinError)
True
>>> issubclass(NegativeKelvinError, Exception)
True

>>> result(1)
>>> result(0)

>>> try:
...     result(-1)
... except NegativeKelvinError:
...     True
True
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
result: Callable[[int], Exception]

# endregion

# Treść zadania
# 1. Sprawdź wartość `value` przekazaną do funkcji `result`
# 2. Jeżeli `value` jest mniejsze niż 0, podnieś `NegativeKelvinError`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `raise`
# - `if`
# endregion

# Dane wejściowe
class NegativeKelvinError(Exception):
    pass

# Oczekiwany wynik
# >>> result(1)
# >>>
# >>> result(0)
# >>>
# >>> result(-1)
# Traceback (most recent call last):
# NegativeKelvinError

# Twoje rozwiązanie
def result(value):
    ...

# Run Doctests
run_doctests(verbose=True)