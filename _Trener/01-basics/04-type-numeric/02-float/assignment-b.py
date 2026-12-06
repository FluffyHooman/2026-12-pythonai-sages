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

>>> assert type(result1) is float, \
'Variable `result1` has an invalid type; expected: `float`.'

>>> assert 'result2' in globals(), \
'Variable `result2` is not defined; assign result of your program to it.'

>>> assert result2 is not Ellipsis, \
'Variable `result2` has an invalid value; assign result of your program to it.'

>>> assert type(result2) is float, \
'Variable `result2` has an invalid type; expected: `float`.'

>>> assert 'result3' in globals(), \
'Variable `result3` is not defined; assign result of your program to it.'

>>> assert result3 is not Ellipsis, \
'Variable `result3` has an invalid value; assign result of your program to it.'

>>> assert type(result3) is float, \
'Variable `result3` has an invalid type; expected: `float`.'

>>> assert 'result4' in globals(), \
'Variable `result4` is not defined; assign result of your program to it.'

>>> assert result4 is not Ellipsis, \
'Variable `result4` has an invalid value; assign result of your program to it.'

>>> assert type(result4) is float, \
'Variable `result4` has an invalid type; expected: `float`.'

>>> result = round(result1, 1)
>>> pprint(result)
435.0

>>> result = round(result2, 1)
>>> pprint(result)
110.0

>>> result = round(result3, 1)
>>> pprint(result)
166.0

>>> result = round(result4, 1)
>>> pprint(result)
149.0
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result1: float
result2: float
result3: float
result4: float

# endregion

# Treść zadania
# 1. Cena usługi wynosi 100.00 EUR
# 2. Zdefiniuj zmienną `result1` z `PRICE` w polskich złotych (PLN)
# 3. Zdefiniuj zmienną `result2` z `PRICE` w dolarach amerykańskich (USD)
# 4. Zdefiniuj zmienną `result3` z `PRICE` w dolarach australijskich (AUD)
# 5. Zdefiniuj zmienną `result4` z `PRICE` w dolarach kanadyjskich (CAD)
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
EUR = 1
PLN = EUR / 4.35
USD = EUR / 1.10
AUD = EUR / 1.66
CAD = EUR / 1.49

PRICE = 100*EUR

# Oczekiwany wynik
# >>> result1
# 435.0
#
# >>> result2
# 110.0
#
# >>> result3
# 166.0
#
# >>> result4
# 149.0

# Twoje rozwiązanie
result1 = ...
result2 = ...
result3 = ...
result4 = ...

# Run Doctests
run_doctests(verbose=True)