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

>>> assert values is not Ellipsis, \
'Variable `values` has an invalid value; assign result of your program to it.'

>>> assert species is not Ellipsis, \
'Variable `species` has an invalid value; assign result of your program to it.'

>>> assert len(values) > 0, \
'Variable `values` has an invalid length; expected more than zero elements.'

>>> assert len(species) > 0, \
'Variable `species` has an invalid length; expected more than zero elements.'

>>> assert type(values) is list, \
'Variable `values` has an invalid type; expected: `list`.'

>>> assert type(species) is str, \
'Variable `species` has an invalid type; expected: `str`.'

>>> assert all(type(x) is float for x in values), \
'Variable `values` has elements of an invalid type; all items should be: `float`.'

>>> values
[5.1, 3.5, 1.4, 0.2]

>>> species
'setosa'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
values: list[float]
species: str

# endregion

# Treść zadania
# 1. Użyj wyrażenia z gwiazdką do odseparowania wartości od nazwy gatunku
# 2. Zdefiniuj zmienną `values` z numerycznymi wartościami
# 3. Zdefiniuj zmienną `species` z nazwą gatunku
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = (5.1, 3.5, 1.4, 0.2, 'setosa')

# Oczekiwany wynik
# >>> values
# [5.1, 3.5, 1.4, 0.2]
#
# >>> species
# 'setosa'

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)