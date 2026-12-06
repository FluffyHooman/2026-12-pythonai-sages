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

>>> assert type(result1) is type(None), \
'Variable `result1` has an invalid type; expected: `None`.'

>>> assert type(result2) is type(None), \
'Variable `result2` has an invalid type; expected: `None`.'

>>> assert type(result3) is type(None), \
'Variable `result3` has an invalid type; expected: `None`.'

>>> type(result1)
<class 'NoneType'>

>>> type(result2)
<class 'NoneType'>

>>> type(result3)
<class 'NoneType'>

>>> result1 is None
True

>>> result2 is not None
False

>>> bool(result3) is not bool(result3) == False
False
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result1: None
result2: None
result3: None

# endregion

# Treść zadania
# 1. Zdefiniuj `result1: bool` z wynikiem `result1 is None == True`
# 2. Zdefiniuj `result2: bool` z wynikiem `result2 is not None == False`
# 3. Zdefiniuj `result3: bool` z wynikiem `bool(result3) is not bool(result3) == False`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> type(result1)
# <class 'NoneType'>
#
# >>> type(result2)
# <class 'NoneType'>
#
# >>> type(result3)
# <class 'NoneType'>

# Twoje rozwiązanie
result1 = ...
result2 = ...
result3 = ...

# Run Doctests
run_doctests(verbose=True)