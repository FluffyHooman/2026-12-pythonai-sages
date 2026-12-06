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

>>> assert type(result1) is tuple, \
'Variable `result1` has an invalid type; expected: `tuple`.'

>>> assert type(result2) is tuple, \
'Variable `result2` has an invalid type; expected: `tuple`.'

>>> assert type(result3) is tuple, \
'Variable `result3` has an invalid type; expected: `tuple`.'

>>> assert type(result4) is tuple, \
'Variable `result4` has an invalid type; expected: `tuple`.'

>>> assert type(result5) is tuple, \
'Variable `result5` has an invalid type; expected: `tuple`.'

>>> assert type(result6) is tuple, \
'Variable `result6` has an invalid type; expected: `tuple`.'

>>> assert result1 == (), \
'Variable `result1` has an invalid value; expected: `()`.'

>>> assert result2 == (1, 2, 3), \
'Variable `result2` has an invalid value; expected: `(1, 2, 3)`.'

>>> assert result3 == (1.1, 2.2, 3.3), \
'Variable `result3` has an invalid value; expected: `(1.1, 2.2, 3.3)`.'

>>> assert result4 == ('a', 'b', 'c'), \
'Variable `result4` has an invalid value; expected: `("a", "b", "c")`.'

>>> assert result5 == (True, False, None), \
'Variable `result5` has an invalid value; expected: `(True, False, None)`.'

>>> assert result6 == (1, 2.2, True, 'a'), \
'Variable `result6` has an invalid value; expected: `(1, 2.2, True, "a")`.'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result1: tuple
result2: tuple[int,int,int]
result3: tuple[float,float,float]
result4: tuple[str,str,str]
result5: tuple[bool,bool,None]
result6: tuple[int,float,bool,str]

# endregion

# Treść zadania
# 1. Zdefiniuj `result1` jako `tuple` bez elementów
# 2. Zdefiniuj `result2` jako `tuple` z elementami: 1, 2, 3
# 3. Zdefiniuj `result3` jako `tuple` z elementami: 1.1, 2.2, 3.3
# 4. Zdefiniuj `result4` jako `tuple` z elementami: 'a', 'b', 'c'
# 5. Zdefiniuj `result5` jako `tuple` z elementami: True, False, None
# 6. Zdefiniuj `result6` jako `tuple` z elementami: 1, 2.2, True, 'a'
# 7. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> result1
# ()
#
# >>> result2
# (1, 2, 3)
#
# >>> result3
# (1.1, 2.2, 3.3)
#
# >>> result4
# ("a", "b", "c")
#
# >>> result5
# (True, False, None)
#
# >>> result6
# (1, 2.2, True, "a")

# Twoje rozwiązanie
result1 = ...
result2 = ...
result3 = ...
result4 = ...
result5 = ...
result6 = ...

# Run Doctests
run_doctests(verbose=True)