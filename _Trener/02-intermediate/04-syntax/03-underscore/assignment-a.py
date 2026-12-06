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

>>> assert firstname is not Ellipsis, \
'Variable `firstname` has an invalid value; assign result of your program to it.'

>>> assert type(firstname) is str, \
'Variable `firstname` has an invalid type; expected: `str`.'

>>> firstname
'Alice'

>>> assert lastname is not Ellipsis, \
'Variable `lastname` has an invalid value; assign result of your program to it.'

>>> assert type(lastname) is str, \
'Variable `lastname` has an invalid type; expected: `str`.'

>>> lastname
'Apricot'

>>> assert _ is not Ellipsis, \
'Variable `_` has an invalid value; assign result of your program to it.'

>>> assert type(_) is int, \
'Variable `_` has an invalid type; expected: `int`.'

>>> _
30
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
firstname: str
lastname: str
_: int

# endregion

# Treść zadania
# 1. Rozpakuj 3 zmienne z krotki `data`
# 2. Pierwszą przypisz do `firstname`, drugą do `lastname`, trzecią do `_`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = ('Alice', 'Apricot', 30)

# Oczekiwany wynik
# >>> firstname
# 'Alice'
#
# >>> lastname
# 'Apricot'

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)