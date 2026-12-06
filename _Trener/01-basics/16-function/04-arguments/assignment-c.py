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

>>> from inspect import isfunction

>>> assert translate is not Ellipsis, \
'Variable `translate` has an invalid value; assign result of your program to it.'

>>> assert isfunction(translate), \
'Object `translate` must be a function'

>>> translate('zażółć')
'zazolc'
>>> translate('gęślą')
'gesla'
>>> translate('jaźń')
'jazn'
>>> translate('zażółć gęślą jaźń')
'zazolc gesla jazn'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
translate: Callable[[str], str]

# endregion

# Treść zadania
# 1. Zdefiniuj funkcję `translate`:
#    - parametr `text: str` (wymagany)
#    - zwróć `str` z przetłumaczonym tekstem
# 2. Jeżeli litera jest w `PL` to podmień literę,
#    w przeciwnym przypadku to weź oryginalną literę
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
PL = {
    'ą': 'a',
    'ć': 'c',
    'ę': 'e',
    'ł': 'l',
    'ń': 'n',
    'ó': 'o',
    'ś': 's',
    'ż': 'z',
    'ź': 'z',
}

# Oczekiwany wynik
# >>> translate('zażółć')
# 'zazolc'
#
# >>> translate('gęślą')
# 'gesla'
#
# >>> translate('jaźń')
# 'jazn'
#
# >>> translate('zażółć gęślą jaźń')
# 'zazolc gesla jazn'

# Twoje rozwiązanie
def translate(string):
    ...

# Run Doctests
run_doctests(verbose=True)