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

>>> assert type(result1) is str, \
'Variable `result1` has an invalid type; expected: `str`.'

>>> assert type(result2) is str, \
'Variable `result2` has an invalid type; expected: `str`.'

>>> assert type(result3) is str, \
'Variable `result3` has an invalid type; expected: `str`.'

>>> assert type(result4) is str, \
'Variable `result4` has an invalid type; expected: `str`.'

>>> pprint(result1)
'Result: 3.142'

>>> pprint(result2)
'Result: 3.14'

>>> pprint(result3)
'Result: 3.1'

>>> pprint(result4)
'Result: 3'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result1: str
result2: str
result3: str
result4: str

# endregion

# Treść zadania
# 1. Liczba Pi to 3.14159
# 2. Zdefiniuj `result1: str` z liczbą zaokrągloną do 3 miejsc po przecinku
# 3. Zdefiniuj `result2: str` z liczbą zaokrągloną do 2 miejsc po przecinku
# 4. Zdefiniuj `result3: str` z liczbą zaokrągloną do 1 miejsca po przecinku
# 5. Zdefiniuj `result4: str` z liczbą zaokrągloną do 0 miejsc po przecinku
# 6. Użyj formatowania f-string
# 7. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `f'{number:.2f}'`
# endregion

# Dane wejściowe
PI = 3.14159

# Oczekiwany wynik
# >>> result1
# 'Result: 3.142'
#
# >>> result2
# 'Result: 3.14'
#
# >>> result3
# 'Result: 3.1'
#
# >>> result4
# 'Result: 3'

# Twoje rozwiązanie
result1 = f'Result: {PI}'
result2 = f'Result: {PI}'
result3 = f'Result: {PI}'
result4 = f'Result: {PI}'

# Run Doctests
run_doctests(verbose=True)