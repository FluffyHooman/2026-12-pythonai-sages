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

>>> assert type(result) is dict, \
'Variable `result` has an invalid type; expected: `dict`.'

>>> assert 'firstname' in result.keys(), \
'Value `firstname` is not in the result keys'

>>> assert 'lastname' in result.keys(), \
'Value `lastname` is not in the result keys'

>>> assert 'age' in result.keys(), \
'Value `age` is not in the result keys'

>>> assert 'Alice' in result.values(), \
'Value `Alice` is not in the result values'

>>> assert 'Apricot' in result.values(), \
'Value `Apricot` is not in the result values'

>>> assert 30 in result.values(), \
'Value `30` is not in the result values'

>>> type(result)
<class 'dict'>
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: dict[str, str | int]

# endregion

# Treść zadania
# 1. Zdefiniuj `result: dict` z:
#    - kluczem `firstname` o wartości 'Alice'
#    - kluczem `lastname` o wartości 'Apricot'
#    - kluczem `age` o wartości 30
# 2. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> type(result)
# <class 'dict'>

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)