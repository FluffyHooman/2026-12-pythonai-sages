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

>>> assert 'result5' in globals(), \
'Variable `result5` is not defined; assign result of your program to it.'

>>> assert result5 is not Ellipsis, \
'Variable `result5` has an invalid value; assign result of your program to it.'

>>> assert 'result6' in globals(), \
'Variable `result6` is not defined; assign result of your program to it.'

>>> assert result6 is not Ellipsis, \
'Variable `result6` has an invalid value; assign result of your program to it.'

>>> assert type(result1) is int, \
'Variable `result1` has an invalid type; expected: `int`.'

>>> assert type(result2) is int, \
'Variable `result2` has an invalid type; expected: `int`.'

>>> assert type(result3) is int, \
'Variable `result3` has an invalid type; expected: `int`.'

>>> assert type(result4) is int, \
'Variable `result4` has an invalid type; expected: `int`.'

>>> assert type(result5) is int, \
'Variable `result5` has an invalid type; expected: `int`.'

>>> assert type(result6) is int, \
'Variable `result6` has an invalid type; expected: `int`.'

>>> assert result1 == 0, \
'Variable `result1` has invalid value. Check your calculations.'

>>> assert result2 == 1, \
'Variable `result2` has invalid value. Check your calculations.'

>>> assert result3 == 1, \
'Variable `result3` has invalid value. Check your calculations.'

>>> assert result4 == 0, \
'Variable `result4` has invalid value. Check your calculations.'

>>> assert result5 == 1, \
'Variable `result5` has invalid value. Check your calculations.'

>>> assert result6 == 3, \
'Variable `result6` has invalid value. Check your calculations.'

>>> pprint(result1)
0
>>> pprint(result2)
1
>>> pprint(result3)
1
>>> pprint(result4)
0
>>> pprint(result5)
1
>>> pprint(result6)
3
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result1: int
result2: int
result3: int
result4: int
result5: int
result6: int

# endregion

# Treść zadania
# 1. Zdefiniuj `result1` z liczba wystąpień 1 w `DATA1`
# 2. Zdefiniuj `result2` z liczba wystąpień 1 w `DATA2`
# 3. Zdefiniuj `result3` z liczba wystąpień 1 w `DATA3`
# 4. Zdefiniuj `result4` z liczba wystąpień 1 w `DATA4`
# 5. Zdefiniuj `result5` z liczba wystąpień 1 w `DATA5`
# 6. Zdefiniuj `result6` z liczba wystąpień 1 w `DATA6`
# 7. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA1 = ()
DATA2 = (1, 2, 3)
DATA3 = (1.0, 2.0, 3.0)
DATA4 = ('1', '2', '3')
DATA5 = (True, False, None)
DATA6 = (1, 1.0, True, '1')

# Oczekiwany wynik
# >>> result1
# 0
#
# >>> result2
# 1
#
# >>> result3
# 1
#
# >>> result4
# 0
#
# >>> result5
# 1
#
# >>> result6
# 3

# Twoje rozwiązanie
result1 = ...
result2 = ...
result3 = ...
result4 = ...
result5 = ...
result6 = ...

# Run Doctests
run_doctests(verbose=True)