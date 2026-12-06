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

>>> class Admin:
...     def __init__(self, firstname, lastname):
...         self.firstname = firstname
...         self.lastname = lastname

>>> User('Alice', 'Apricot') == User('Alice', 'Apricot')
True

>>> User('Alice', 'Apricot') == User('Bob', 'Blackthorn')
False

>>> User('Alice', 'Apricot') == User('Alice', 'Blackthorn')
False

>>> User('Alice', 'Apricot') == User('Bob', 'Apricot')
False

>>> User('Alice', 'Apricot') == Admin('Alice', 'Apricot')
False
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
User: type
__eq__: Callable[[object, object], bool]

# endregion

# Treść zadania
# 1. Nadpisz operator ``==``, tak aby dwa obiekty `User` były równe
# 2. Pamiętaj aby sprawdzić czy `other` jest instancją tej samej klasy
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> User('Alice', 'Apricot') == User('Alice', 'Apricot')
# True
#
# >>> User('Alice', 'Apricot') == User('Bob', 'Blackthorn')
# False
#
# >>> User('Alice', 'Apricot') == User('Alice', 'Blackthorn')
# False
#
# >>> User('Alice', 'Apricot') == User('Bob', 'Apricot')
# False
#
# >>> User('Alice', 'Apricot') == Admin('Alice', 'Apricot')
# False

# Twoje rozwiązanie
class User:
    def __init__(self, firstname, lastname):
        self.firstname = firstname
        self.lastname = lastname

# Run Doctests
run_doctests(verbose=True)