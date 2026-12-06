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
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
km_to_meters: Callable[[int|float], float]

# endregion

# Treść zadania
# 1. Napisz doctesty do funkcji, która przeliczy dystans podany w kilometrach na metry
# 2. Poprawne argumenty:
#    - `int`
#    - `float`
# 3. Niepoprawne argumenty, podnieś wyjątek `TypeError`:
#    - `str`
#    - `list[int]`
#    - `list[float]`
#    - `bool`
#    - any other type
# 4. Zwracany dystans musi być float
# 5. Zwracany dystans nie może być ujemny
# 6. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - 1 km = 1000 m
# endregion

# Dane wejściowe
def km_to_meters(kilometers):
    if type(kilometers) not in {int, float}:
        raise TypeError('Invalid argument type')
    if kilometers < 0:
        raise ValueError('Argument must be not negative')
    return float(kilometers * 1000)

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)