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

>>> from inspect import isabstract, isclass, ismethod, signature, get_annotations

>>> assert isclass(Account), \
'Object `Account` has an invalid type; expected: `class`.'

>>> assert isabstract(Account)
>>> assert hasattr(Account, '__init__'), \
'Object `Account` has an invalid attribute; expected: to have an attribute `__init__`.'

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

>>> get_annotations(Account)
{'firstname': <class 'str'>, 'lastname': <class 'str'>}

>>> get_annotations(Account.__init__)
{'firstname': <class 'str'>, 'lastname': <class 'str'>, 'return': None}

>>> get_annotations(Account.login)
{'username': <class 'str'>, 'password': <class 'str'>, 'return': None}

>>> get_annotations(Account.logout)
{'return': None}

>>> assert isclass(User), \
'Object `User` has an invalid type; expected: `class`.'

>>> result = User(firstname='Alice', lastname='Apricot')

>>> assert hasattr(result, '__init__'), \
'Object `result` has an invalid attribute; expected: to have an attribute `__init__`.'

>>> assert hasattr(result, 'logout'), \
'Object `result` has an invalid attribute; expected: to have an attribute `logout`.'

>>> assert hasattr(result, 'login'), \
'Object `result` has an invalid attribute; expected: to have an attribute `login`.'

>>> assert ismethod(result.__init__)
>>> assert ismethod(result.logout)
>>> assert ismethod(result.login)

>>> signature(result.__init__)  # doctest: +NORMALIZE_WHITESPACE
<Signature (firstname: str, lastname: str) -> None>
>>> signature(result.login)
<Signature (username: str, password: str) -> None>
>>> signature(result.logout)
<Signature () -> None>

>>> assert result.login('alice', 'secret') is None, 'Do not implement login() method'

>>> assert result.logout() is None, 'Do not implement logout() method'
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
# 1. Zdefiniuj klasę `User` implementującą `Account`
# 2. Nadpisz wszystkie metody abstrakcyjne, pozostaw `pass` jako treść
# 3. Zwróć uwagę na anotacje typów
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
class Account(ABC):
    firstname: str
    lastname: str

    def __init__(self, firstname: str, lastname: str) -> None:
        self.firstname = firstname
        self.lastname = lastname

    @abstractmethod
    def login(self, username: str, password: str) -> None:
        raise NotImplementedError

    @abstractmethod
    def logout(self) -> None:
        raise NotImplementedError

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)