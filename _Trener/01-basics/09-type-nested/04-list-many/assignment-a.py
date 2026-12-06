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

>>> assert type(result) is list, \
'Variable `result` has an invalid type; expected: `list`.'

>>> assert len(result) == 3, \
'Variable `result` has an invalid length; expected: `3`.'

>>> assert (1, 2, 3) in result
>>> assert [1.1, 2.2, 3.3] in result
>>> assert {'red', 'green', 'blue'} in result
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: list[tuple|list|set]

# endregion

# Treść zadania
# 1. Stwórz zagnieżdżoną listę `result` z elementami:
#    - tuple: 1, 2, 3
#    - list: 1.1, 2.2, 3.3
#    - set: 'red', 'green', 'blue'
# 2. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> result
# [(1, 2, 3), [1.1, 2.2, 3.3], {'red', 'green', 'blue'}]

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)