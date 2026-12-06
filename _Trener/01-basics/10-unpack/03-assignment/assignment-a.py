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

>>> assert lastname is not Ellipsis, \
'Variable `lastname` has an invalid value; assign result of your program to it.'

>>> assert age is not Ellipsis, \
'Variable `age` has an invalid value; assign result of your program to it.'

>>> assert type(firstname) is str, \
'Variable `firstname` has an invalid type; expected: `str`.'

>>> assert type(lastname) is str, \
'Variable `lastname` has an invalid type; expected: `str`.'

>>> assert type(age) is int, \
'Variable `age` has an invalid type; expected: `int`.'

>>> result = open(__file__).read()
>>> assert 'firstname, lastname, age' + ' = ' + 'DATA' in result, \
'Use unpack assignment'

>>> firstname
'Alice'

>>> lastname
'Apricot'

>>> age
30
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
DATA: list[str | int]
firstname: str
lastname: str
age: int

# endregion

# Treść zadania
# 1. Odseparuj imię, nazwisko i wiek ze zmiennej `DATA`
# 2. Zdefiniuj zmienną `firstname` z imieniem
# 3. Zdefiniuj zmienną `lastname` z nazwiskiem
# 4. Zdefiniuj zmienną `age` z wiekiem
# 5. Użyj przypisania z rozpakowaniem (unpack assignment)
# 6. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = ['Alice', 'Apricot', 30]

# Oczekiwany wynik
# >>> firstname
# 'Alice'
#
# >>> lastname
# 'Apricot'
#
# >>> age
# 30

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)