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

>>> assert Enum in Currency.mro(), \
'Class `Currency` has an invalid type; expected: `Enum`.'

>>> assert len(Currency) == 3, \
'Variable `Currency` has an invalid length; expected: `3`.'

>>> assert hasattr(Currency, 'PLN'), \
'Object `Currency` has an invalid attribute; expected: to have an attribute `PLN`.'

>>> assert hasattr(Currency, 'EUR'), \
'Object `Currency` has an invalid attribute; expected: to have an attribute `EUR`.'

>>> assert hasattr(Currency, 'USD'), \
'Object `Currency` has an invalid attribute; expected: to have an attribute `USD`.'

>>> assert Currency.PLN.value == 1.00
>>> assert Currency.EUR.value == 4.28
>>> assert Currency.USD.value == 3.70
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
Currency: type[Enum]

# endregion

# Importy
from enum import Enum

# Treść zadania
# 1. Zdefiniuj enum `Currency`:
# - nazwa: PLN, wartość: 1.00
# - nazwa: EUR, wartość: 4.28
# - nazwa: USD, wartość: 3.70
# 2. Użyj `Enum`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> Currency.PLN.value
# 1.00
#
# >>> Currency.EUR.value
# 4.28
#
# >>> Currency.USD.value
# 3.70

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)