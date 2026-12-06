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

>>> assert host is not Ellipsis, \
'Variable `host` has an invalid value; assign result of your program to it.'

>>> assert type(ip) is str, \
'Variable `ip` has an invalid type; expected: `str`.'

>>> assert type(host) is str, \
'Variable `host` has an invalid type; expected: `str`.'

>>> result = open(__file__).read()
>>> assert 'ip, host' + ' = ' + 'DATA' in result, \
'Use unpack assignment'

>>> ip
'127.0.0.1'

>>> host
'localhost'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
ip: str
host: str

# endregion

# Treść zadania
# 1. Podziel dane wejściowe i odseparuj adres ip i nazwę hosta
# 2. Zdefiniuj `ip: str` z adresem IP, np.: '127.0.0.1'
# 3. Zdefiniuj `host: str` z nazwą hosta, np.: 'localhost'
# 4. Użyj przypisania z rozpakowaniem (unpack assignment)
# 5. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `str.split()`
# endregion

# Dane wejściowe
DATA = '127.0.0.1 localhost'

# Oczekiwany wynik
# >>> ip
# '127.0.0.1'
#
# >>> host
# 'localhost'

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)