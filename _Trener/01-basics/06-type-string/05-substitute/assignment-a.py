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
>>> assert type(result1) is str, \
'Variable `result1` has an invalid type; expected: `str`.'
>>> result1
'Hello World'

>>> assert 'result2' in globals(), \
'Variable `result2` is not defined; assign result of your program to it.'

>>> assert result2 is not Ellipsis, \
'Variable `result2` has an invalid value; assign result of your program to it.'
>>> assert type(result2) is str, \
'Variable `result2` has an invalid type; expected: `str`.'
>>> result2
'Hello World\\n'

>>> assert 'result3' in globals(), \
'Variable `result3` is not defined; assign result of your program to it.'

>>> assert result3 is not Ellipsis, \
'Variable `result3` has an invalid value; assign result of your program to it.'
>>> assert type(result3) is str, \
'Variable `result3` has an invalid type; expected: `str`.'
>>> result3
'\\t Hello World'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result1: str
result2: str
result3: str

# endregion

# Treść zadania
# 1. Zdefiniuj zmienną `result1` z `DATA` usuniętymi whitespace po obu stronach
# 2. Zdefiniuj zmienną `result2` z `DATA` obciętym tylko z lewej strony
# 3. Zdefiniuj zmienną `result3` z `DATA` obciętym tylko z prawej strony
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = '\t Hello World\n'

# Oczekiwany wynik
# >>> result1
# 'Hello World'
#
# >>> result2
# 'Hello World\n'
#
# >>> result3
# '\t Hello World'

# Twoje rozwiązanie
result1 = ...
result2 = ...
result3 = ...

# Run Doctests
run_doctests(verbose=True)