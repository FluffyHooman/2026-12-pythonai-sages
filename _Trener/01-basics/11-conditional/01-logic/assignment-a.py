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

>>> assert 'result1' in globals(), \
'Variable `result1` is not defined; assign result of your program to it.'

>>> assert result1 is not Ellipsis, \
'Variable `result1` has an invalid value; assign result of your program to it.'

>>> assert type(result1) is bool, \
'Variable `result1` has an invalid type; expected: `bool`.'

>>> assert (not True) == result1, \
'Variable `result2` has invalid value, check calculation'

>>> assert 'result2' in globals(), \
'Variable `result2` is not defined; assign result of your program to it.'

>>> assert result2 is not Ellipsis, \
'Variable `result2` has an invalid value; assign result of your program to it.'

>>> assert type(result2) is bool, \
'Variable `result2` has an invalid type; expected: `bool`.'

>>> assert (not False) == result2, \
'Variable `result2` has invalid value, check calculation'

>>> type(result1)
<class 'bool'>

>>> type(result2)
<class 'bool'>
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result1: bool
result2: bool

# endregion

# Treść zadania
# 1. Zdefiniuj `result1: bool` z wynikiem `bool(not True)`
# 2. Zdefiniuj `result2: bool` z wynikiem `bool(not False)`
# 3. Wymagania niefunkcjonalne:
#    - uruchom doctesty - wszystkie muszą się powieść
#    - w miejsce trzech kropek (`...`) wstawiaj tylko `True` lub `False`
#    - nie ewaluuj wyrażeń w REPL'u ani w skrypcie Python
#    - wpisz to co Ci sie wydaje, że jest wynikiem
#    - zadanie sprawdza, czy rozumiesz typ bool

# Oczekiwany wynik
# >>> type(result1)
# <class 'bool'>
#
# >>> type(result2)
# <class 'bool'>

# Twoje rozwiązanie
result1 = ...
result2 = ...

# Run Doctests
run_doctests(verbose=True)