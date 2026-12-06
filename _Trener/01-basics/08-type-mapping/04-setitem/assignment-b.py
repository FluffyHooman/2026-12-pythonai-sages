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

>>> from pprint import pprint

>>> assert type(result) is dict, \
'Variable `result` has an invalid type; expected: `dict`.'

>>> assert all(type(x) is str for x in result.keys()), \
'Variable `result.keys()` has elements of an invalid type; all items should be: `str`.'

>>> assert 'firstname' in result.keys()
>>> assert 'lastname' in result.keys()
>>> assert 'age' in result.keys()

>>> assert 'Alice' in result.values()
>>> assert 'Apricot' in result.values()
>>> assert 30 not in result.values()
>>> assert None in result.values()

>>> pprint(result, width=40, sort_dicts=False)
{'firstname': 'Alice',
 'lastname': 'Apricot',
 'age': None}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: dict[str,str|int|None]

# endregion

# Treść zadania
# 1. Użyj `result: dict`
# 2. Zmień wartość dla klucza 'age' na None
# 3. Użyj metody `update`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `dict.update(key=value)`
# endregion

# Dane wejściowe
result = {
    'firstname': 'Alice',
    'lastname': 'Apricot',
    'age': 30,
}

# Oczekiwany wynik
# >>> result
# {'firstname': 'Alice',
#  'lastname': 'Apricot',
#  'age': None}

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)