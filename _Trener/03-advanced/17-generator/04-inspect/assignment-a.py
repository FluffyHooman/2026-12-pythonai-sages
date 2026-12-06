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

>>> list(function(DATA, age_limit=18))
['Alice', 'Bob', 'Carol', 'Dave', 'Eve']

>>> list(generator(DATA, age_limit=18))
['Alice', 'Bob', 'Carol', 'Dave', 'Eve']

>>> getsizeof(function(DATA, age_limit=18))
120
>>> getsizeof(function(DATA*10, age_limit=18))
472
>>> getsizeof(function(DATA*100, age_limit=18))
4216

>>> getsizeof(generator(DATA, age_limit=18))
248
>>> getsizeof(generator(DATA*10, age_limit=18))
248
>>> getsizeof(generator(DATA*100, age_limit=18))
248
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable, Generator
function: Callable[[list[float|str], str], list[float]]
generator: Callable[[list[float|str], str], Generator[list[float], None, None]]

# endregion

# Treść zadania
# 1. Napisz filtr dla `DATA` zwracający `firstname`
#    jeśli użytkownik ma `age` większe lub równe `age_limit`
# 2. Zaimplementuj rozwiązanie wykorzystując funkcję
# 3. Zaimplementuj rozwiązanie wykorzystując generator i słowo kluczowe `yield`
# 4. Porównaj wyniki obu używając `sys.getsizeof()`
# 5. Co się stanie, gdy ilość danych będzie większa?
# 6. Zwróć uwagę, że w zależności od wersji Python wartości getsizeof
#    dla funkcji i generatora mogą się nieznaczenie różnić:
#    - 248 bajtów dla generator w Python 3.15
#    - 224 bajtów dla generator w Python 3.14
#    - 216 bajtów dla generator w Python 3.13
#    - 216 bajtów dla generator w Python 3.12
#    - 224 bajtów dla generator w Python 3.11
#    - 104 bajtów dla generator w Python 3.10
#    - 112 bajtów dla generator w Python 3.9
#    - 112 bajtów dla generator w Python 3.8
#    - 120 bajtów dla generator w Python 3.7
# 7. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = [
    ('Alice', 'Apricot', 30),
    ('Bob', 'Blackthorn', 31),
    ('Carol', 'Corn', 32),
    ('Dave', 'Durian', 33),
    ('Eve', 'Elderberry', 34),
    ('Mallory', 'Melon', 15),
]

# Oczekiwany wynik
# >>> getsizeof(function(DATA, age_limit=18))
# 120
# >>> getsizeof(function(DATA*10, age_limit=18))
# 472
# >>> getsizeof(function(DATA*100, age_limit=18))
# 4216
#
# >>> getsizeof(generator(DATA, age_limit=18))
# 248
# >>> getsizeof(generator(DATA*10, age_limit=18))
# 248
# >>> getsizeof(generator(DATA*100, age_limit=18))
# 248

# Twoje rozwiązanie
def function(data: list, age_limit: str):
    for firstname, lastname, age in data:
        if age >= age_limit:
            ...

def generator(data: list, age_limit: str):
    for firstname, lastname, age in data:
        if age >= age_limit:
            ...

# Run Doctests
run_doctests(verbose=True)