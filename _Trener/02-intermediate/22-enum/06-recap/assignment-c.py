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

>>> assert Enum in HttpStatus.mro(), \
'HttpStatus must be an Enum'

>>> assert len(HttpStatus) == 3, \
'Variable `HttpStatus` has an invalid length; expected: `3`.'

>>> assert hasattr(HttpStatus, 'OK'), \
'Object `HttpStatus` has an invalid attribute; expected: to have an attribute `OK`.'

>>> assert hasattr(HttpStatus, 'NOT_FOUND'), \
'Object `HttpStatus` has an invalid attribute; expected: to have an attribute `NOT_FOUND`.'

>>> assert hasattr(HttpStatus, 'BAD_REQUEST'), \
'Object `HttpStatus` has an invalid attribute; expected: to have an attribute `BAD_REQUEST`.'

>>> assert HttpStatus.OK.value == 200
>>> assert HttpStatus.NOT_FOUND.value == 404
>>> assert HttpStatus.BAD_REQUEST.value == 500
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
HttpStatus: type[Enum]

# endregion

# Importy
from enum import Enum

# Treść zadania
# 1. Zdefiniuj enum `HttpStatus`:
# - nazwa: OK, wartość: 200
# - nazwa: NOT_FOUND, wartość: 404
# - nazwa: BAD_REQUEST, wartość: 500
# 2. Użyj `Enum`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> HttpStatus.OK.value
# 200
#
# >>> HttpStatus.NOT_FOUND.value
# 404
#
# >>> HttpStatus.BAD_REQUEST.value
# 500

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)