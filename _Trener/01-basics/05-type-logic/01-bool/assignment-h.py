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

>>> assert 'result2' in globals(), \
'Variable `result2` is not defined; assign result of your program to it.'

>>> assert result2 is not Ellipsis, \
'Variable `result2` has an invalid value; assign result of your program to it.'

>>> assert type(result2) is bool, \
'Variable `result2` has an invalid type; expected: `bool`.'

>>> assert 'result3' in globals(), \
'Variable `result3` is not defined; assign result of your program to it.'

>>> assert result3 is not Ellipsis, \
'Variable `result3` has an invalid value; assign result of your program to it.'

>>> assert type(result3) is bool, \
'Variable `result3` has an invalid type; expected: `bool`.'

>>> assert 'result4' in globals(), \
'Variable `result4` is not defined; assign result of your program to it.'

>>> assert result4 is not Ellipsis, \
'Variable `result4` has an invalid value; assign result of your program to it.'

>>> assert type(result4) is bool, \
'Variable `result4` has an invalid type; expected: `bool`.'

>>> assert 'result5' in globals(), \
'Variable `result5` is not defined; assign result of your program to it.'

>>> assert result5 is not Ellipsis, \
'Variable `result5` has an invalid value; assign result of your program to it.'

>>> assert type(result5) is bool, \
'Variable `result5` has an invalid type; expected: `bool`.'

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

>>> pprint(result1)
False

>>> pprint(result2)
False

>>> pprint(result3)
True

>>> pprint(result4)
True

>>> pprint(result5)
False
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result1: bool
result2: bool
result3: bool
result4: bool
result5: bool

# endregion

# Treść zadania
# 1. Zdefiniuj `result1: bool` z wynikiem `bool(int('0'))`
# 2. Zdefiniuj `result2: bool` z wynikiem `bool(float('0.0'))`
# 3. Zdefiniuj `result3: bool` z wynikiem `bool(bool('False'))`
# 4. Zdefiniuj `result4: bool` z wynikiem `bool(bool(' '))`
# 5. Zdefiniuj `result5: bool` z wynikiem `bool(str(''))`
# 6. Wymagania niefunkcjonalne:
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

# Twoje rozwiązanie
result1 = ...
result2 = ...
result3 = ...
result4 = ...
result5 = ...

# Run Doctests
run_doctests(verbose=True)