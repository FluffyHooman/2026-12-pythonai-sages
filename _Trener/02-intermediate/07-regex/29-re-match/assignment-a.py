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

>>> def is_valid_phone(number):
...     if re.match(result, number):
...         return True
...     else:
...         return False

>>> is_valid_phone('+48 (12) 355 5678')
False
>>> is_valid_phone('+48 123 555 678')
True
>>> is_valid_phone('123 555 678')
False
>>> is_valid_phone('+48 12 355 5678')
True
>>> is_valid_phone('+48 123-555-678')
False
>>> is_valid_phone('+48 123 555 6789')
False
>>> is_valid_phone('+1 (123) 555-6789')
False
>>> is_valid_phone('+1 (123).555.6789')
False
>>> is_valid_phone('+1 800-python')
False
>>> is_valid_phone('+48123555678')
False
>>> is_valid_phone('+48 123 555 678 wew. 1337')
False
>>> is_valid_phone('+48 123555678,1')
False
>>> is_valid_phone('+48 123555678,1,2,3')
False
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: str

# endregion

# Importy
import re

# Treść zadania
# 1. Zdefiniuj `cell: str` pasujący do `+## ### ### ###`
# 2. Zdefiniuj `work: str` pasujący do `+## ## ### ####`
# 3. Zdefiniuj `result: str` chwytającym format `cell` lub `work`
# 4. Gdzie `#` jest cyfrą
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - Use f-string formatting to combine both formats
# - Use alternative `|` inside of round brackets `(...|...)`
# - Use beginning `^` and end `$` of a line
# endregion

# Oczekiwany wynik
# >>> is_valid_phone('+48 (12) 355 5678')
# False
# >>> is_valid_phone('+48 123 555 678')
# True
# >>> is_valid_phone('123 555 678')
# False
# >>> is_valid_phone('+48 12 355 5678')
# True
# >>> is_valid_phone('+48 123-555-678')
# False
# >>> is_valid_phone('+48 123 555 6789')
# False
# >>> is_valid_phone('+1 (123) 555-6789')
# False
# >>> is_valid_phone('+1 (123).555.6789')
# False
# >>> is_valid_phone('+1 800-python')
# False
# >>> is_valid_phone('+48123555678')
# False
# >>> is_valid_phone('+48 123 555 678 wew. 1337')
# False
# >>> is_valid_phone('+48 123555678,1')
# False
# >>> is_valid_phone('+48 123555678,1,2,3')
# False

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)