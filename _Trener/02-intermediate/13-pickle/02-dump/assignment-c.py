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

>>> result = pickle.loads(result)

>>> assert type(result) is dict, \
'Variable `result` has an invalid type; expected: `dict`.'

>>> from pprint import pprint
>>> pprint(result, width=79, sort_dicts=False)
{'firstname': 'Alice', 'lastname': 'Apricot', 'age': 30}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: bytes

# endregion

# Importy
import pickle

# Treść zadania
# 1. Zdefiniuj `result: bytes` z serializowanym `DATA`
# 2. Użyj modułu `pickle`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = {'firstname': 'Alice', 'lastname': 'Apricot', 'age': 30}

# Oczekiwany wynik
# >>> result
# {'firstname': 'Alice', 'lastname': 'Apricot', 'age': 30}

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)