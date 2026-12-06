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

>>> assert type(result) is str, \
'Variable `result` has an invalid type; expected: `str`.'

>>> assert input.call_count == 1, \
'Function `input` was not called; call function using `input(...)`.'

>>> assert input.call_args, \
'Function `input` was not called with proper prompt; call function using `input(prompt)`.'

>>> result
'Alice'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: str

# endregion

# Importy
from unittest.mock import Mock
input = Mock(side_effect=['Alice'])

# Treść zadania
# 1. Poproś użytkownika o wprowadzenie imienia
# 2. Zdefiniuj `result: str` z tekstem wprowadzonym od użytkownika
# 3. Skorzystaj z funkcji `input()`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> result
# 'Alice'

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)