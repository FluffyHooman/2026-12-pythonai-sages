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

>>> assert ip is not Ellipsis, \
'Variable `ip` has an invalid value; assign result of your program to it.'

>>> assert hosts is not Ellipsis, \
'Variable `hosts` has an invalid value; assign result of your program to it.'

>>> assert type(ip) is str, \
'Variable `ip` has an invalid type; expected: `str`.'

>>> assert type(hosts) is list, \
'Variable `hosts` has an invalid type; expected: `list`.'

>>> assert all(type(x) is str for x in hosts), \
'Variable `hosts` has elements of an invalid type; all items should be: `str`.'

>>> assert '' not in hosts, \
'Do not pass any arguments to str.split() method'

>>> ip
'127.0.0.1'

>>> hosts
['example.com', 'example.net', 'example.org']
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
ip: str
hosts: list[str]

# endregion

# Treść zadania
# 0. Zwróć uwagę, że to zadanie jest bardzo podobne do poprzedniego,
#    ale dane wejściowe (`DATA`) są trochę inne
# 1. Użyj wyrażenia z gwiazdką do odseparowania adresu ip od hostów
# 2. Zdefiniuj zmienną `ip` z adresem ip
# 3. Zdefiniuj zmienną `hosts` z listą hostów
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `str.split()`
# endregion

# Dane wejściowe
DATA = '127.0.0.1 example.com example.net example.org'

# Oczekiwany wynik
# >>> ip
# '127.0.0.1'
#
# >>> hosts
# ['example.com', 'example.net', 'example.org']

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)