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

>>> assert sys.version_info >= (3, 12), \
'Python has an is invalid version; expected: `3.12` or newer.'

>>> assert 'greeting' in globals(), \
'Variable `greeting` is not defined; assign result of your program to it.'

>>> assert greeting is not Ellipsis, \
'Variable `greeting` has an invalid value; assign result of your program to it.'

>>> from inspect import isfunction
>>> assert isfunction(greeting), \
'Object `greeting` has an invalid type; expected: `function`.'

>>> greeting(hour=11)  # doctest: +ELLIPSIS
<function say_goodmorning at 0x...>

>>> greeting(hour=12)  # doctest: +ELLIPSIS
<function say_goodevening at 0x...>
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
type func = Callable[[], str]
greeting: Callable[[int], func]

# endregion

# Treść zadania
# 1. Zmodyfikuj funkcję `greeting`
# 2. W zależności od wartości `hour` zwróć funkcję:
#    - jeśli `hour` < 12: zwróć funkcję `say_goodmorning`
#    - jeśli `hour` >= 12: zwróć funkcję `say_goodevening`
# 3. Zdefiniuj zmienną `result` z rozwiązaniem
# 4. Nie waliduj `hour`, użytkownik zawsze poda liczbę całkowitą z zakresu 0-23
# 5. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
def say_goodmorning():
    return 'good morning'

def say_goodevening():
    return 'good evening'

# Oczekiwany wynik
# >>> greeting(hour=11)
# <function say_goodmorning at 0x...>
#
# >>> greeting(hour=12)
# <function say_goodevening at 0x...>

# Twoje rozwiązanie
def greeting(hour):
    ...

# Run Doctests
run_doctests(verbose=True)