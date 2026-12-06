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

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is dict, \
'Variable `result` has an invalid type; expected: `dict`.'

>>> result  # doctest: +NORMALIZE_WHITESPACE
{'firstname': 'Alice',
 'lastname': 'Apricot',
 'username': 'alice',
 'password': 'secret',
 'age': 30,
 'email': 'alice@example.com',
 'is_active': True,
 'is_staff': True,
 'is_admin': False}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: dict[str, str|int|bool]

# endregion

# Importy
from functools import reduce
from operator import or_

# Treść zadania
# 1. Zredukuj `DATA` aby scalić wszystkie słowniki w jeden słownik
# 4. Użyj `operator.or_()`
# 3. Użyj `functools.reduce()`
# 4. Zdefiniuj zmienną `result` z rozwiązaniem
# 5. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `reduce(callable, iterable)`
# - `operator.or_()`
# endregion

# Dane wejściowe
DATA = (
    {'firstname': 'Alice', 'lastname': 'Apricot'},
    {'username': 'alice', 'password': 'secret'},
    {'age': 30, 'email': 'alice@example.com'},
    {'is_active': True, 'is_staff': True, 'is_admin': False}
)

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)