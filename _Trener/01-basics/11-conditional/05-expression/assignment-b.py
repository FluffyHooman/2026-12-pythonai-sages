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

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is str, \
'Variable `result` has an invalid type; expected: `str`.'

>>> assert result in ('IPv4', 'IPv6'), \
'Variable `result` must be either `IPv4` or `IPv6`'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: str

# endregion

# Treść zadania
# 1. Użytkownik podał adres IP
# 1. Do `result: str` przypisz czy `IP_ADDRESS` jest protokołu IPv4 czy IPv6:
#    - `IPv4` jeżeli jest kropka `.` w adresie IP
#    - `IPv6` jeżeli kropki nie ma
# 2. Użyj ternary operator (`a if CONDITION else b`)
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `in`
# - In IPv6 address there is no dot `.`
# - IPv4 example: `127.0.0.1`
# - IPv6 example: `2001:0db8:85a3:0000:0000:8a2e:0370:7334`
# endregion

# Dane wejściowe
IP_ADDRESS = '127.0.0.1'

# Oczekiwany wynik
# >>> result
# 'IPv4'

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)