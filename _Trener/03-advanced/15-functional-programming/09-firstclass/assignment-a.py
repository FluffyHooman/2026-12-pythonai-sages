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

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> from inspect import isfunction
>>> assert isfunction(result), \
'Object `result` has an invalid type; expected: `function`.'

>>> result  # doctest: +ELLIPSIS
<function say_hello at 0x...>

>>> result()
'hello'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
result: Callable[[], str]

# endregion

# Treść zadania
# 1. Przypisz funkcję `say_hello` do zmiennej
# 2. Zdefiniuj zmienną `result` z rozwiązaniem
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
def say_hello():
    return 'hello'

# Oczekiwany wynik
# >>> result
# <function say_hello at 0x...>
#
# >>> result()
# 'hello'

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)