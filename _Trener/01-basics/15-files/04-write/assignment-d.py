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

>>> from os import remove
>>> result = open(FILE).read()
>>> remove(FILE)

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is str, \
'Variable `result` has an invalid type; expected: `str`.'

>>> assert result.endswith('\\n'), \
'File must ends with newline `\\\\n` character'

>>> print(result)
Alice,Apricot,30
<BLANKLINE>
"""
from doctest import testmod as run_doctests

# endregion

# Treść zadania
# 1. Zapisz `DATA` do pliku `FILE`
# 2. Użyj przecinek jako separatora pól
# 3. Użyj newline jako terminator linii
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - Add newline `\n` at the end of each line and a file
# - `[str(x) for x in ...]`
# - `str.join()`
# - `with`
# - `open`
# endregion

# Dane wejściowe
FILE = '_temporary.txt'
DATA = ('Alice', 'Apricot', 30)

# Oczekiwany wynik
# >>> print(result)
# Alice,Apricot,30
# <BLANKLINE>

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)