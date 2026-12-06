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

>>> from inspect import isclass, ismethod

>>> assert isclass(User), \
'Object `User` has an invalid type; expected: `class`.'

>>> assert hasattr(User, '__init__'), \
'Class `User` has an invalid attribute; expected: to have an attribute `__init__`.'

>>> assert hasattr(User, 'set_password'), \
'Class `User` has an invalid attribute; expected: to have an attribute `set_password`.'

>>> assert hasattr(User, 'undo'), \
'Class `User` has an invalid attribute; expected: to have an attribute `undo`.'

>>> alice = User(username='alice', password='secret')
>>> assert alice.password == 'secret'

>>> alice.set_password('qwerty')
>>> assert alice.password == 'qwerty'

>>> alice.undo()
>>> assert alice.password == 'secret'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable, List, Any
User: type
UserMemento: type
History: type
create_memento: Callable[[object], object]
restore_from_memento: Callable[[object, object], None]
save: Callable[[object, object], None]
undo: Callable[[object], object]

# endregion

# Treść zadania
# 1. Zmodyfikuj klasę User
# 2. Dodaj funkcjonalność zapamiętywania i przywracania zmian hasła
# 3. Zaimplementuj wzorzec Pamiątka
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie
class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def set_password(self, new_password):
        self.password = new_password

    def undo(self):
        raise NotImplementedError

# Run Doctests
run_doctests(verbose=True)