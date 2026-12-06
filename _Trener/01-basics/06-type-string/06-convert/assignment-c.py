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

>>> assert len(result) == 3, \
'Variable `result` has an invalid length; expected: `3`.'

>>> assert type(result) is list, \
'Variable `result` has an invalid type; expected: `list`.'

>>> line = 'Alice'
>>> assert line in result, f'Line "{line}" is not in the result'

>>> line = 'Bob'
>>> assert line in result, f'Line "{line}" is not in the result'

>>> line = 'Carol'
>>> assert line in result, f'Line "{line}" is not in the result'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: list[str]

# endregion

# Treść zadania
# 1. Podziel `DATA` po znakach newline (`\n`)
# 2. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = 'Alice\nBob\nCarol'

# Oczekiwany wynik
# >>> result
# ['Alice', 'Bob', 'Carol']

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)