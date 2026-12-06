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

>>> from inspect import isfunction

>>> assert isfunction(is_valid), \
'Object `is_valid` has an invalid type; expected `function`.'

>>> assert isfunction(transform), \
'Object `transform` has an invalid type; expected `function`.'

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is map, \
'Variable `result` has an invalid type; expected: `map`.'

>>> result = list(result)

>>> from pprint import pprint
>>> pprint(result)
[{'hosts': ['localhost'], 'ip': '127.0.0.1'},
 {'hosts': ['mycomputer'], 'ip': '127.0.0.1'},
 {'hosts': ['example.com'], 'ip': '172.16.0.1'},
 {'hosts': ['example.edu', 'example.org'], 'ip': '192.168.0.1'},
 {'hosts': ['example.net'], 'ip': '10.0.0.1'},
 {'hosts': ['broadcasthost'], 'ip': '255.255.255.255'},
 {'hosts': ['localhost'], 'ip': '::1'}]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: map

# endregion

# Treść zadania
# 0. Zauważ, że to zadanie od poprzedniego różni się jednym znakiem w `DATA`
# 1. Odfiltruj linie z `DATA` gdy:
#    - linia jest pusta
#    - linia ma tylko spacje
#    - zaczyna się od # (komentarz)
# 2. Użyj `filter()` aby zaaplikować funkcję `is_valid()` do DATA
# 3. Zdefiniuj `result: map` z wynikiem
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `filter()`
# - `map()`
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

def is_valid(line):
    if len(line) == 0:
        return False
    if line.startswith('#'):
        return False
    return True

def transform(line):
    ip, *hosts = line.split()
    return {'ip': ip, 'hosts': hosts}

# Oczekiwany wynik
# >>> result
# [{'hosts': ['localhost'], 'ip': '127.0.0.1'},
#  {'hosts': ['mycomputer'], 'ip': '127.0.0.1'},
#  {'hosts': ['example.com'], 'ip': '172.16.0.1'},
#  {'hosts': ['example.edu', 'example.org'], 'ip': '192.168.0.1'},
#  {'hosts': ['example.net'], 'ip': '10.0.0.1'},
#  {'hosts': ['broadcasthost'], 'ip': '255.255.255.255'},
#  {'hosts': ['localhost'], 'ip': '::1'}]

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)