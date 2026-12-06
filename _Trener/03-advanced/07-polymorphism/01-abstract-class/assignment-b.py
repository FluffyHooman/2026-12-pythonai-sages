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
'Class `Account` has an invalid type; expected: `class`.'

>>> assert isclass(User), \
'Class `User` has an invalid type; expected: `class`.'

>>> assert isabstract(Account), \
'Class `Account` has an invalid type; expected: `abstract class`.'

>>> assert not isabstract(User), \
'Class `User` has an invalid type; expected: not `abstract class`.'

>>> assert hasattr(Account, 'login'), \
'Class `Account` has an invalid attribute; expected: to have an attribute `login`.'

>>> assert hasattr(Account, 'logout'), \
'Class `Account` has an invalid attribute; expected: to have an attribute `logout`.'

>>> assert hasattr(User, 'login'), \
'Class `User` has an invalid attribute; expected: to have an attribute `login`.'

>>> assert hasattr(User, 'logout'), \
'Class `User` has an invalid attribute; expected: to have an attribute `logout`.'

>>> assert not hasattr(User.login, '__isabstractmethod__'), \
'Class `User.login` has an invalid attribute; expected: not to have `__isabstractmethod__`.'

>>> assert not hasattr(User.logout, '__isabstractmethod__'), \
'Class `User.logout` has an invalid attribute; expected: not to have `__isabstractmethod__`.'

>>> assert hasattr(Account.login, '__isabstractmethod__'), \
'Class `Account.login` has an invalid attribute; expected: to have an attribute `__isabstractmethod__`.'

>>> assert hasattr(Account.logout, '__isabstractmethod__'), \
'Class `Account.logout` has an invalid attribute; expected: to have an attribute `__isabstractmethod__`.'

>>> assert Account.login.__isabstractmethod__ == True
>>> assert Account.logout.__isabstractmethod__ == True

>>> result = Account()
Traceback (most recent call last):
TypeError: Can't instantiate abstract class Account without an implementation for abstract methods 'login', 'logout'
>>> result = User()
>>> assert ismethod(result.login)
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
Account: type
User: type
login: abstractmethod
logout: abstractmethod

# endregion

# Importy
from abc import ABC, abstractmethod

# Treść zadania
# 1. Zdefiniuj klasę `User` dziedziczące po `Account`
# 2. Nadpisz wszystkie metody abstrakcyjne, pozostaw `pass` jako treść
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
class Account(ABC):
    @abstractmethod
    def login(self):
        raise NotImplementedError

    @abstractmethod
    def logout(self):
        raise NotImplementedError

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)