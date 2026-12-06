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

>>> from inspect import isfunction, isgeneratorfunction
>>> assert isfunction(adults)
>>> assert not isgeneratorfunction(adults)

>>> list(adults(users))
['Alice', 'Bob', 'Carol', 'Dave', 'Eve']
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
adults: Callable[[list[tuple[str,str,int]]], list[str]]

# endregion

# Treść zadania
# 1. Zdefiniuj funkcję `adults(users) -> list[str]`
# 2. Funkcja zwraca imiona (firstname) użytkowników pełnoletnich (wiek >= 18)
# 3. Nie używaj słowa kluczowego `yield`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = [
    ('firstname', 'lastname', 'age'),
    ('Alice', 'Apricot', 30),
    ('Bob', 'Blackthorn', 31),
    ('Carol', 'Corn', 32),
    ('Dave', 'Durian', 33),
    ('Eve', 'Elderberry', 34),
    ('Mallory', 'Melon', 15),
]

header, *users = DATA

# Oczekiwany wynik
# >>> list(adults(users))
# ['Alice', 'Bob', 'Carol', 'Dave', 'Eve']

# Twoje rozwiązanie
def adults(users):
    ...

# Run Doctests
run_doctests(verbose=True)