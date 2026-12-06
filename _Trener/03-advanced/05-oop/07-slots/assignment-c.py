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

>>> assert sys.version_info >= (3, 10), \
'Python has an is invalid version; expected: `3.10` or newer.'

>>> from dataclasses import is_dataclass

>>> assert hasattr(User, '__slots__'), \
'Object `User` has an invalid attribute; expected: to have an attribute `__slots__`.'

>>> assert 'firstname' in User.__slots__
>>> assert 'lastname' in User.__slots__

>>> assert User is not Ellipsis, \
'Variable `User` has an invalid value; assign result of your program to it.'

>>> assert type(User) is type, \
'Variable `User` has an invalid type; expected: `type`.'

>>> assert not is_dataclass(User), \
'Class User cannot be dataclass'

>>> result = User(firstname='Alice', lastname='Apricot')
>>> assert not hasattr(result, '__dict__'), \
'Object `result` has an invalid attribute; expected: not to have `__dict__`.'

>>> assert not hasattr(result, '__weakref__'), \
'Object `result` has an invalid attribute; expected: not to have `__weakref__`.'
"""
from doctest import testmod as run_doctests

# endregion

# Treść zadania
# 1. Zdefiniuj klasę `User` z slotami:
#    - `firstname: str`
#    - `lastname: str`
# 2. Zdefiniuj metodę `__init__()`
# 3. Nie używaj dataclass
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie
class User:
    __slots__ = ('firstname', 'lastname')

# Run Doctests
run_doctests(verbose=True)