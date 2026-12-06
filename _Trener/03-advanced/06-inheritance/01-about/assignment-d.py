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

>>> from inspect import isclass

>>> assert isclass(Account), \
'Object `Account` has an invalid type; expected: `class`.'

>>> assert isclass(User), \
'Object `User` has an invalid type; expected: `class`.'

>>> assert isclass(Admin), \
'Object `Admin` has an invalid type; expected: `class`.'

>>> assert issubclass(Account, Account)
>>> assert issubclass(Account, User)
>>> assert issubclass(Account, Admin)

>>> assert len(Account.__subclasses__()) == 0
>>> assert len(User.__subclasses__()) == 1
>>> assert len(Admin.__subclasses__()) == 1
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
Account: type
User: type
Admin: type

# endregion

# Treść zadania
# 1. Zdefiniuj klasę `User` inheriting from `object`
# 2. Zdefiniuj klasę `Admin` inheriting from `object`
# 3. Zdefiniuj klasę `Account` dziedziczącą po `User` i `Admin`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)