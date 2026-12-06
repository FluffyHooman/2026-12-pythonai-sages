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

>>> from inspect import isclass, isabstract, ismethod

>>> assert isclass(Account), \
'Object `Account` has an invalid type; expected: `class`.'

>>> assert isabstract(Account)
>>> assert hasattr(Account, 'login'), \
'Object `Account` has an invalid attribute; expected: to have an attribute `login`.'

>>> assert hasattr(Account, 'logout'), \
'Object `Account` has an invalid attribute; expected: to have an attribute `logout`.'

>>> assert hasattr(Account.login, '__isabstractmethod__'), \
'Object `Account.login` has an invalid attribute; expected: to have an attribute `__isabstractmethod__`.'

>>> assert hasattr(Account.logout, '__isabstractmethod__'), \
'Object `Account.logout` has an invalid attribute; expected: to have an attribute `__isabstractmethod__`.'

>>> assert Account.login.__isabstractmethod__ == True
>>> assert Account.logout.__isabstractmethod__ == True

>>> result = Account()
Traceback (most recent call last):
TypeError: Can't instantiate abstract class Account without an implementation for abstract methods 'login', 'logout'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
Account: type
login: abstractmethod
logout: abstractmethod

# endregion

# Importy
from abc import ABC, abstractmethod

# Treść zadania
# 1. Stwórz klasę abstrakcyjną `Account`
# 2. Zdefiniuj metody abstrakcyjne `login()` i `logout()`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)