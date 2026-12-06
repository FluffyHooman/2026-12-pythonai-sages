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

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is float, \
'Variable `result` has an invalid type; expected: `float`.'

>>> result = round(result, 2)
>>> pprint(result)
1225.49
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: float

# endregion

# Treść zadania
# 1. Cena `PRICE` wynosi 1013.25 EUR netto
# 2. Podatek `TAX` wynosi 20.946%
# 3. Zdefiniuj zmienną `result` z ceną brutto (cena z podatkiem)
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
EUR = 1.00
TAX = 0.20946

PRICE = 1013.25*EUR

# Oczekiwany wynik
# >>> result
# 1225.49

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)