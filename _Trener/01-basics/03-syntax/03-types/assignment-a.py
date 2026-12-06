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
'Python 3.9+ required'

>>> assert 'result1' in globals(), \
'Variable `result1` is not defined; assign result of your program to it.'

>>> assert result1 is not Ellipsis, \
'Variable `result1` has an invalid value; assign result of your program to it.'

>>> assert type(result1) is int, \
'Variable `result1` has an invalid type; expected: `int`.'

>>> assert result1 == 1, \
'Variable `result1` has invalid value, should be 1'

>>> assert 'result2' in globals(), \
'Variable `result2` is not defined; assign result of your program to it.'

>>> assert result2 is not Ellipsis, \
'Variable `result2` has an invalid value; assign result of your program to it.'

>>> assert type(result2) is float, \
'Variable `result2` has an invalid type; expected: `float`.'

>>> assert result2 == 1.0, \
'Variable `result2` has invalid value, should be 1.0'

>>> assert 'result3' in globals(), \
'Variable `result3` is not defined; assign result of your program to it.'

>>> assert result3 is not Ellipsis, \
'Variable `result3` has an invalid value; assign result of your program to it.'

>>> assert type(result3) is bool, \
'Variable `result3` has an invalid type; expected: `bool`.'

>>> assert result3 is True, \
'Variable `result3` has invalid value, should be True'

>>> assert 'result4' in globals(), \
'Variable `result4` is not defined; assign result of your program to it.'

>>> assert result4 is not Ellipsis, \
'Variable `result4` has an invalid value; assign result of your program to it.'

>>> assert type(result4) is type(None), \
'Variable `result4` has an invalid type; expected: `type(None)`.'

>>> assert result4 is None, \
'Variable `result4` has invalid value, should be None'

>>> assert 'result5' in globals(), \
'Variable `result5` is not defined; assign result of your program to it.'

>>> assert result5 is not Ellipsis, \
'Variable `result5` has an invalid value; assign result of your program to it.'

>>> assert type(result5) is str, \
'Variable `result5` has an invalid type; expected: `str`.'

>>> assert result5 == 'hello', \
'Variable `result5` has invalid value, should be "hello"'

>>> from pprint import pprint
>>> pprint(result1)
1
>>> pprint(result2)
1.0
>>> pprint(result3)
True
>>> pprint(result4)
None
>>> pprint(result5)
'hello'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result1: int
result2: float
result3: bool
result4: None
result5: str

# endregion

# Treść zadania
# 1. Zdefiniuj zmienną `result1` z wartością 1
# 2. Zdefiniuj zmienną `result2` z wartością 1.0
# 3. Zdefiniuj zmienną `result3` z wartością True
# 4. Zdefiniuj zmienną `result4` z wartością None
# 5. Zdefiniuj zmienną `result5` z wartością 'hello'
# 6. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> result1
# 1
#
# >>> result2
# 1.0
#
# >>> result3
# True
#
# >>> result4
# None
#
# >>> result5
# 'hello'

# Twoje rozwiązanie
result1 = ...
result2 = ...
result3 = ...
result4 = ...
result5 = ...

# Run Doctests
run_doctests(verbose=True)