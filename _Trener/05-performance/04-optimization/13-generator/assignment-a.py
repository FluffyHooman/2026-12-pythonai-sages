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

>>> from sys import getsizeof
>>> from inspect import isfunction, isgeneratorfunction

>>> assert isfunction(function)
>>> assert isgeneratorfunction(generator)

>>> list(function(DATA, 'setosa'))
[[5.1, 3.5, 1.4, 0.2], [4.7, 3.2, 1.3, 0.2]]
>>> list(generator(DATA, 'setosa'))
[[5.1, 3.5, 1.4, 0.2], [4.7, 3.2, 1.3, 0.2]]

>>> getsizeof(function(DATA, 'setosa'))
88
>>> getsizeof(function(DATA*10, 'setosa'))
248
>>> getsizeof(function(DATA*100, 'setosa'))
1656

>>> getsizeof(generator(DATA, 'setosa'))
232
>>> getsizeof(generator(DATA*10, 'setosa'))
232
>>> getsizeof(generator(DATA*100, 'setosa'))
232
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable, Generator
function: Callable[[list[float|str], str], list[float]]
generator: Callable[[list[float|str], str], Generator[list[float], None, None]]

# endregion

# Treść zadania
# 1. Napisz filtr dla `DATA` zwracający `features: list[float]` dla danego gatunku `species: str`
# 2. Zaimplementuj rozwiązanie wykorzystując funkcję
# 3. Zaimplementuj rozwiązanie wykorzystując generator i słowo kluczowe `yield`
# 4. Porównaj wyniki obu używając `sys.getsizeof()`
# 5. Co się stanie, gdy ilość danych będzie większa?
# 6. Zwróć uwagę, że w zależności od wersji Python i systemu operacyjnego wartości getsizeof
#    dla funkcji i generatora mogą się nieznaczenie różnić:
#    - 232 dla generator w Python 3.15
#    - 224 dla generator w Python 3.14
#    - 216 dla generator w Python 3.13
#    - 216 dla generator w Python 3.12
#    - 224 dla generator w Python 3.11
#    - 104 dla generator w Python 3.10
#    - 112 dla generator w Python 3.9
#    - 112 dla generator w Python 3.8
#    - 120 dla generator w Python 3.7
# 7. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = [
    (5.8, 2.7, 5.1, 1.9, 'virginica'),
    (5.1, 3.5, 1.4, 0.2, 'setosa'),
    (5.7, 2.8, 4.1, 1.3, 'versicolor'),
    (6.3, 2.9, 5.6, 1.8, 'virginica'),
    (6.4, 3.2, 4.5, 1.5, 'versicolor'),
    (4.7, 3.2, 1.3, 0.2, 'setosa'),
]

# Oczekiwany wynik
# >>> getsizeof(function(DATA, 'setosa'))
# 88
# >>> getsizeof(function(DATA*10, 'setosa'))
# 248
# >>> getsizeof(function(DATA*100, 'setosa'))
# 1656
#
# >>> getsizeof(generator(DATA, 'setosa'))
# 232
# >>> getsizeof(generator(DATA*10, 'setosa'))
# 232
# >>> getsizeof(generator(DATA*100, 'setosa'))
# 232

# Twoje rozwiązanie
def function(data: list, species: str):
    ...

def generator(data: list, species: str):
    ...

# Run Doctests
run_doctests(verbose=True)