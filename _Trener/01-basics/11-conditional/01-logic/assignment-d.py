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

>>> assert bool(True or True and True) == result1, \
'Variable `result1` has invalid value'

>>> assert 'result2' in globals(), \
'Variable `result2` is not defined; assign result of your program to it.'

>>> assert result2 is not Ellipsis, \
'Variable `result2` has an invalid value; assign result of your program to it.'

>>> assert type(result2) is bool, \
'Variable `result2` has an invalid type; expected: `bool`.'

>>> assert bool(True or False and True) == result2, \
'Variable `result2` has invalid value'

>>> assert 'result3' in globals(), \
'Variable `result3` is not defined; assign result of your program to it.'

>>> assert result3 is not Ellipsis, \
'Variable `result3` has an invalid value; assign result of your program to it.'

>>> assert type(result3) is bool, \
'Variable `result3` has an invalid type; expected: `bool`.'

>>> assert bool(False or True and True) == result3, \
'Variable `result3` has invalid value'

>>> assert 'result4' in globals(), \
'Variable `result4` is not defined; assign result of your program to it.'

>>> assert result4 is not Ellipsis, \
'Variable `result4` has an invalid value; assign result of your program to it.'

>>> assert type(result4) is bool, \
'Variable `result4` has an invalid type; expected: `bool`.'

>>> assert bool(False or False and True) == result4, \
'Variable `result4` has invalid value'

>>> assert 'result5' in globals(), \
'Variable `result5` is not defined; assign result of your program to it.'

>>> assert result5 is not Ellipsis, \
'Variable `result5` has an invalid value; assign result of your program to it.'

>>> assert type(result5) is bool, \
'Variable `result5` has an invalid type; expected: `bool`.'

>>> assert bool(True and True or True) == result5, \
'Variable `result5` has invalid value'

>>> assert 'result6' in globals(), \
'Variable `result6` is not defined; assign result of your program to it.'

>>> assert result6 is not Ellipsis, \
'Variable `result6` has an invalid value; assign result of your program to it.'

>>> assert type(result6) is bool, \
'Variable `result6` has an invalid type; expected: `bool`.'

>>> assert bool(True and False or True) == result6, \
'Variable `result6` has invalid value'

>>> assert 'result7' in globals(), \
'Variable `result7` is not defined; assign result of your program to it.'

>>> assert result7 is not Ellipsis, \
'Variable `result7` has an invalid value; assign result of your program to it.'

>>> assert type(result7) is bool, \
'Variable `result7` has an invalid type; expected: `bool`.'

>>> assert bool(False and True or True) == result7, \
'Variable `result7` has invalid value'

>>> assert 'result8' in globals(), \
'Variable `result8` is not defined; assign result of your program to it.'

>>> assert result8 is not Ellipsis, \
'Variable `result8` has an invalid value; assign result of your program to it.'

>>> assert type(result8) is bool, \
'Variable `result8` has an invalid type; expected: `bool`.'

>>> assert bool(False and False or True) == result8, \
'Variable `result8` has invalid value'

>>> type(result1)
<class 'bool'>

>>> type(result2)
<class 'bool'>

>>> type(result3)
<class 'bool'>

>>> type(result4)
<class 'bool'>

>>> type(result5)
<class 'bool'>

>>> type(result6)
<class 'bool'>

>>> type(result7)
<class 'bool'>

>>> type(result8)
<class 'bool'>
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result1: bool
result2: bool
result3: bool
result4: bool
result5: bool
result6: bool
result7: bool
result8: bool

# endregion

# Treść zadania
# 1. Zdefiniuj `result1: bool` z wynikiem `bool(True or True and True)`
# 2. Zdefiniuj `result2: bool` z wynikiem `bool(True or False and True)`
# 3. Zdefiniuj `result3: bool` z wynikiem `bool(False or True and True)`
# 4. Zdefiniuj `result4: bool` z wynikiem `bool(False or False and True)`
# 5. Zdefiniuj `result5: bool` z wynikiem `bool(True and True or True)`
# 6. Zdefiniuj `result6: bool` z wynikiem `bool(True and False or True)`
# 7. Zdefiniuj `result7: bool` z wynikiem `bool(False and True or True)`
# 8. Zdefiniuj `result8: bool` z wynikiem `bool(True and False or True)`
# 9. Wymagania niefunkcjonalne:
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
#
# >>> type(result3)
# <class 'bool'>
#
# >>> type(result4)
# <class 'bool'>
#
# >>> type(result5)
# <class 'bool'>
#
# >>> type(result6)
# <class 'bool'>
#
# >>> type(result7)
# <class 'bool'>
#
# >>> type(result8)
# <class 'bool'>

# Twoje rozwiązanie
result1 = ...
result2 = ...
result3 = ...
result4 = ...
result5 = ...
result6 = ...
result7 = ...
result8 = ...

# Run Doctests
run_doctests(verbose=True)