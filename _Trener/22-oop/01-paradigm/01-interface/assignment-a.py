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
>>> from inspect import isfunction

>>> assert hasattr(Account, '__init__'), \
'Object `Account` has an invalid attribute; expected: to have an attribute `__init__`.'

>>> assert hasattr(Account, 'login'), \
'Object `Account` has an invalid attribute; expected: to have an attribute `login`.'

>>> assert hasattr(Account, 'logout'), \
'Object `Account` has an invalid attribute; expected: to have an attribute `logout`.'

>>> assert isfunction(Account.__init__), \
'Attribute `Account.__init__` has an invalid type; expected: `function`.'

>>> assert isfunction(Account.login), \
'Attribute `Account.login` has an invalid type; expected: `function`.'

>>> assert isfunction(Account.logout), \
'Attribute `Account.logout` has an invalid type; expected: `function`.'

>>> mark = Account(username='mwatney', password='Ares3')
Traceback (most recent call last):
NotImplementedError

>>> Account.login(None)
Traceback (most recent call last):
NotImplementedError

>>> Account.logout(None)
Traceback (most recent call last):
NotImplementedError
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
Account: type
__init__: Callable[[object, str, str], Exception]
login: Callable[[object], Exception]
logout: Callable[[object], Exception]

# endregion

# Treść zadania
# 1. Zdefiniuj interfejs `Account` z:
#    - Metody: `__init__()`, `login()`, `logout()`
#    - Parametry init: `username`, `password`
# 2. Wszystkie metody muszą podnosić wyjątek `NotImplementedError`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)