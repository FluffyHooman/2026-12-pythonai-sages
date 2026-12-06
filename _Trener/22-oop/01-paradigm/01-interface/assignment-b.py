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

>>> assert issubclass(User, Account), \
'Class `User` has an invalid superclass; expected: `Account`.'

>>> assert hasattr(User, '__init__'), \
'Class `User` has an invalid attribute; expected: to have an attribute `__init__`.'

>>> assert hasattr(User, 'login'), \
'Class `User` has an invalid attribute; expected: to have an attribute `login`.'

>>> assert hasattr(User, 'logout'), \
'Class `User` has an invalid attribute; expected: to have an attribute `logout`.'

>>> assert isfunction(User.__init__)
>>> assert isfunction(User.login)
>>> assert isfunction(User.logout)

>>> User.__annotations__  # doctest: +NORMALIZE_WHITESPACE
{'username': <class 'str'>,
 'password': <class 'str'>}

>>> mark = User(username='mwatney', password='Ares3')
>>> mark.login()
'User login'
>>> mark.logout()
'User logout'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
User: type
__init__: Callable[[object, str, str], Exception]
login: Callable[[object], Exception]
logout: Callable[[object], Exception]

# endregion

# Treść zadania
# 1. Stwórz klasę `User` implementującą `Account`
# 2. Zaimplementuj metody:
#    - `__init__` ustawia pola klasy
#    - `login()` zwraca 'User login'
#    - `logout()` zwraca 'User logout'
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `vars(self).values()`
# endregion

# Dane wejściowe
class Account:
    def __init__(self, username: str, password: str) -> None:
        raise NotImplementedError

    def login(self) -> str:
        raise NotImplementedError

    def logout(self) -> str:
        raise NotImplementedError

# Twoje rozwiązanie
class User(Account):
    ...

# Run Doctests
run_doctests(verbose=True)