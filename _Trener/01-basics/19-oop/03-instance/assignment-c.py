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

>>> from inspect import isclass
>>> assert isclass(User), \
'Object `User` has an invalid type; expected: `class`.'

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is type, \
'Variable `result` has an invalid type; expected: `type`.'

>>> print(result)  # doctest: +ELLIPSIS
<class '....User'>
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: type

# endregion

# Treść zadania
# 1. Zdefiniuj `result: type` z wynikiem sprawdzania typu `alice`
# 2. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
class User:
    pass

alice = User()

# Oczekiwany wynik
# >>> print(result)
# <class '....User'>

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)