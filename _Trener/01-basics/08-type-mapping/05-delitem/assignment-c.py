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

>>> assert result is None, \
'Variable `result` has an invalid type; it should be: `dict`.'

>>> assert type(DATA) is dict, \
'Variable `DATA` has an invalid type; expected: `dict`.'

>>> assert DATA == {}, \
'Variable `data` has an invalid value; clear it.'

>>> pprint(result)
None
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: None

# endregion

# Treść zadania
# 1. Użyj `DATA: dict`
# 2. Zdefiniuj `result: None` z wynikiem wyczyszczenia wszystkich wartości
# 3. Użyj metodę `clear`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `dict.clear()`
# endregion

# Dane wejściowe
DATA = {
    'firstname': 'Alice',
    'lastname': 'Apricot',
    'age': 30,
}

# Oczekiwany wynik
# >>> result
# None

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)