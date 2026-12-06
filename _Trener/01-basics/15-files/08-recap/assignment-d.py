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

>>> from pprint import pformat
>>> from os import remove; remove(FILE)

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is list, \
'Variable `result` has an invalid type; expected: `list`.'

>>> assert all(type(x) is dict for x in result), \
'Variable `result` has elements of an invalid type; all items should be: `dict`.'

>>> assert [x['ip'] for x in result].count('127.0.0.1') == 1, \
'You did not merge hosts for the same ip (127.0.0.1)'

>>> result = pformat(result, sort_dicts=False, width=120)
>>> print(result)
[{'ip': '127.0.0.1', 'hosts': ['localhost', 'mycomputer']},
 {'ip': '172.16.0.1', 'hosts': ['example.com']},
 {'ip': '192.168.0.1', 'hosts': ['example.edu', 'example.org']},
 {'ip': '10.0.0.1', 'hosts': ['example.net']},
 {'ip': '255.255.255.255', 'hosts': ['broadcasthost']},
 {'ip': '::1', 'hosts': ['localhost']}]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: list[dict]

# endregion

# Treść zadania
# 1. Zmodyfikuj kod poniżej
# 2. Wczytaj `FILE` do `result: list[dict]`:
#    - ip: str - adres IP
#    - hosts: list[str] - lista hostów
# 3. Pomiń linię jeżeli:
#    - jest pusta
#    - ma same białe znaki
#    - zaczyna się od komentarza `#`
# 4. Scal hosty dla tego samego adresu IP
# 5. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `with`
# - `open()`
# - `str.strip()`
# - `str.split()` - without an argument
# - `len()`
# - `str.startswith()`
# - `result = True if ... else False`
# endregion

# Dane wejściowe
FILE = '_temporary.txt'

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

with open(FILE, mode='w') as file:
    file.write(DATA)

# Oczekiwany wynik
# >>> result
# [{'ip': '127.0.0.1', 'hosts': ['localhost', 'mycomputer']},
#  {'ip': '172.16.0.1', 'hosts': ['example.com']},
#  {'ip': '192.168.0.1', 'hosts': ['example.edu', 'example.org']},
#  {'ip': '10.0.0.1', 'hosts': ['example.net']},
#  {'ip': '255.255.255.255', 'hosts': ['broadcasthost']},
#  {'ip': '::1', 'hosts': ['localhost']}]

# Twoje rozwiązanie
result = []

with open(FILE) as file:
    for line in file:
        line = line.strip()
        if len(line) == 0:
            continue
        if line.startswith('#'):
            continue
        ip = line.split()[0]
        hosts = line.split()[1:]

# Run Doctests
run_doctests(verbose=True)