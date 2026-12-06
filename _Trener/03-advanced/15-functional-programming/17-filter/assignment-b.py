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

>>> assert type(result) is filter, \
'Variable `result` has an invalid type; expected: `filter`.'

>>> result = tuple(result)

>>> assert all(type(x) is str for x in result), \
'Variable `result` has elements of an invalid type; all items should be: `str`.'

>>> from pprint import pprint
>>> pprint(result, width=72, sort_dicts=False)
('127.0.0.1       localhost',
 '127.0.0.1       mycomputer',
 '172.16.0.1      example.com',
 '192.168.0.1     example.edu example.org',
 '10.0.0.1        example.net',
 '255.255.255.255 broadcasthost',
 '::1             localhost')
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: filter

# endregion

# Treść zadania
# 1. Zdefiniuj `result: filter` z poprawnymi liniami z `DATA`
# 2. Linia jest poprawna gdy:
#    - linia nie jest pusta
#    - linia nie jest tylko whitespace'ami
#    - nie zaczyna się od # (komentarz)
# 2. Użyj `filter()`
# 3. Zdefiniuj `result: filter` z wynikiem
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `filter()`
# - `str.splitlines()`
# - `str.startswith()`
# - `len()`
# endregion

# Dane wejściowe
DATA = """##
# File: /etc/hosts
# - ip: internet protocol address (IPv4 or IPv6)
# - hosts: host names
 ##

127.0.0.1       localhost
127.0.0.1       mycomputer
172.16.0.1      example.com
192.168.0.1     example.edu example.org
10.0.0.1        example.net
255.255.255.255 broadcasthost
::1             localhost
"""

# Oczekiwany wynik
# >>> result
# ('127.0.0.1       localhost',
#  '127.0.0.1       mycomputer',
#  '172.16.0.1      example.com',
#  '192.168.0.1     example.edu example.org',
#  '10.0.0.1        example.net',
#  '255.255.255.255 broadcasthost',
#  '::1             localhost')

# Twoje rozwiązanie
def valid(line):
    if len(line) == 0:
        return False
    if line.isspace():
        return False
    if line.strip().startswith('#'):
        return False
    return True

result = ...

# Run Doctests
run_doctests(verbose=True)