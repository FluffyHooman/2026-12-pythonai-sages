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

>>> from os import remove
>>> remove(FILE)

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is tuple, \
'Variable `result` has an invalid type; expected: `tuple`.'

>>> assert all(type(x) in (str, int) for x in result), \
'All rows in `result` should be float or str or int'

>>> print(result)
('Alice', 'Apricot', 30)
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: tuple[str,str,int]

# endregion

# Treść zadania
# 1. Wczytaj zawartość pliku `FILE` jako ciąg znaków (`str`)
# 2. Usuń znak końca linii (`\n`)
# 3. Podziel linię po przecinku (`,`)
# 4. Przekonwertuj wartości numeryczne do liczby całkowitej (`int`)
# 5. Stwórz krotkę (`tuple`) z wartościami dla imię, nazwisko i wiek
# 6. Zdefiniuj zmienną `result` z rozwiązaniem
# 7. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `with`
# - `open()`
# - Comprehension
# - `str.strip()`
# - `str.split()`
# - `int()`
# - `tuple()`
# endregion

# Dane wejściowe
FILE = '_temporary.txt'
DATA = 'Alice,Apricot,30\n'

with open(FILE, mode='wt') as file:
    file.write(DATA)

# Oczekiwany wynik
# >>> result
# ('Alice', 'Apricot', 30)

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)