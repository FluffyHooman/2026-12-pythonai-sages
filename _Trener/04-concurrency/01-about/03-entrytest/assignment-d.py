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

>>> result = list(result)
>>> assert len(result) > 0, \
'Variable `result` has an invalid length; expected more than zero elements.'

>>> assert type(result) is list, \
'Variable `result` has an invalid type; expected: `list`.'

>>> assert all(type(x) is dict for x in result), \
'Variable `result` has elements of an invalid type; all items should be: `dict`.'

>>> from pprint import pprint
>>> pprint(result, width=120, sort_dicts=False)
[{'ip': '127.0.0.1', 'hosts': ['localhost']},
 {'ip': '127.0.0.1', 'hosts': ['mycomputer']},
 {'ip': '172.16.0.1', 'hosts': ['example.com']},
 {'ip': '192.168.0.1', 'hosts': ['example.edu', 'example.org']},
 {'ip': '10.0.0.1', 'hosts': ['example.net']},
 {'ip': '255.255.255.255', 'hosts': ['broadcasthost']},
 {'ip': '::1', 'hosts': ['localhost']}]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: list[dict[str, str|list[str]]]

# endregion

# Treść zadania
# 1. Pomijając komentarze (`#`) i puste linie wyciągnij z `DATA`
#    adresy IP i hosty, a następnie zbierz je w jednej liście jako dicty,
#    przykład: [{'ip': '127.0.0.1', 'hosts': ['example.com', 'example.org']}, ...]
# 2. Każda linia ma być osobnym słownikiem
# 3. Zwróć uwagę, że dla 127.0.0.1 będą dwa osobne wiersze (nie łącz ich)
# 4. Zdefiniuj zmienną `result: list[dict]` z wynikiem, gdzie każdy dict ma klucze:
#    - ip: str
#    - hosts: list[str]
# 5. Uruchom doctesty - wszystkie muszą się powieść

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
# [{'ip': '127.0.0.1', 'hosts': ['localhost']},
#  {'ip': '127.0.0.1', 'hosts': ['mycomputer']},
#  {'ip': '172.16.0.1', 'hosts': ['example.com']},
#  {'ip': '192.168.0.1', 'hosts': ['example.edu', 'example.org']},
#  {'ip': '10.0.0.1', 'hosts': ['example.net']},
#  {'ip': '255.255.255.255', 'hosts': ['broadcasthost']},
#  {'ip': '::1', 'hosts': ['localhost']}]

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)