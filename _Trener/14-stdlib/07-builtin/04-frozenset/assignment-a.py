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

>>> assert 'result1' in globals(), \
'Variable `result1` is not defined; assign result of your program to it.'

>>> assert result1 is not Ellipsis, \
'Variable `result1` has an invalid value; assign result of your program to it.'

>>> assert 'result2' in globals(), \
'Variable `result2` is not defined; assign result of your program to it.'

>>> assert result2 is not Ellipsis, \
'Variable `result2` has an invalid value; assign result of your program to it.'

>>> assert 'result3' in globals(), \
'Variable `result3` is not defined; assign result of your program to it.'

>>> assert result3 is not Ellipsis, \
'Variable `result3` has an invalid value; assign result of your program to it.'

>>> assert 'result4' in globals(), \
'Variable `result4` is not defined; assign result of your program to it.'

>>> assert result4 is not Ellipsis, \
'Variable `result4` has an invalid value; assign result of your program to it.'

>>> assert 'result5' in globals(), \
'Variable `result5` is not defined; assign result of your program to it.'

>>> assert result5 is not Ellipsis, \
'Variable `result5` has an invalid value; assign result of your program to it.'

>>> assert type(result1) is frozenset, \
'Variable `result1` has an invalid type; expected: `frozenset`.'

>>> assert type(result2) is frozenset, \
'Variable `result2` has an invalid type; expected: `frozenset`.'

>>> assert type(result3) is frozenset, \
'Variable `result3` has an invalid type; expected: `frozenset`.'

>>> assert type(result4) is frozenset, \
'Variable `result4` has an invalid type; expected: `frozenset`.'

>>> assert type(result5) is frozenset, \
'Variable `result5` has an invalid type; expected: `frozenset`.'

>>> assert result1 == frozenset({1, 2, 3}), \
'Variable `result1` has an invalid value; expected: `frozenset({1, 2, 3})`.'

>>> assert result2 == frozenset({1.1, 2.2, 3.3}), \
'Variable `result2` has an invalid value; expected: `frozenset({1.1, 2.2, 3.3})`.'

>>> assert result3 == frozenset({'a', 'b', 'c'}), \
'Variable `result3` has an invalid value; expected: `frozenset({"a", "b", "c"})`.'

>>> assert result4 == frozenset({True, False}), \
'Variable `result4` has an invalid value; expected: `frozenset({True, False})`.'

>>> assert result5 == frozenset({1, 2.2, True, 'a'}), \
'Variable `result5` has an invalid value; expected: `frozenset({1, 2.2, True, "a"})`.'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result1: frozenset[int]
result2: frozenset[float]
result3: frozenset[str]
result4: frozenset[bool]
result5: frozenset[int|float|bool|str]

# endregion

# Treść zadania
# 1. Stwórz frozensety:
#    - `result1` z elementami: 1, 2, 3
#    - `result2` z elementami: 1.1, 2.2, 3.3
#    - `result3` z elementami: 'a', 'b', 'c'
#    - `result4` z elementami: True, False, True
#    - `result5` z elementami: 1, 2.2, True, 'a'
# 2. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie
result1 = ...
result2 = ...
result3 = ...
result4 = ...
result5 = ...

# Run Doctests
run_doctests(verbose=True)