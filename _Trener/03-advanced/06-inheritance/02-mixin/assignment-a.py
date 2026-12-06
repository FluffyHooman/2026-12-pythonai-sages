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

>>> assert isclass(UserPermissions), \
'Object `UserPermissions` has an invalid type; expected: `class`.'

>>> assert isclass(AdminPermissions), \
'Object `AdminPermissions` has an invalid type; expected: `class`.'

>>> assert isclass(Account), \
'Object `Account` has an invalid type; expected: `class`.'

>>> result = Account()

>>> assert isinstance(result, Account), \
'Account instance must be instance of Account'

>>> assert isinstance(result, UserPermissions), \
'Account instance must be instance of UserPermissions'

>>> assert isinstance(result, AdminPermissions), \
'Account instance must be instance of AdminPermissions'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
UserPermissions: type
AdminPermissions: type
Account: type

# endregion

# Treść zadania
# 1. Zdefiniuj klasę `UserPermissions`
# 2. Zdefiniuj klasę `AdminPermissions`
# 3. Zdefiniuj klasę `Account` z klas `UserPermissions`, `AdminPermissions`
# 4. Użyj klas domieszkowych (mixin)
# 5. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)