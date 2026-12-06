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

>>> assert hasattr(Account, '__init__'), \
'Object `Account` has an invalid attribute; expected: to have an attribute `__init__`.'

>>> assert hasattr(Account, 'deposit'), \
'Object `Account` has an invalid attribute; expected: to have an attribute `deposit`.'

>>> assert hasattr(Account, 'balance'), \
'Object `Account` has an invalid attribute; expected: to have an attribute `balance`.'

>>> assert hasattr(Account, 'undo'), \
'Object `Account` has an invalid attribute; expected: to have an attribute `undo`.'

>>> account = Account()

>>> account.deposit(100.00)
>>> account.balance
100.0

>>> account.deposit(50.00)
>>> account.balance
150.0

>>> account.deposit(25.00)
>>> account.balance
175.0

>>> account.undo()
>>> account.balance
150.0
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
Account: type
Transaction: type
History: type

# endregion

# Importy
from dataclasses import dataclass, field
from datetime import datetime
from uuid import uuid4

# Treść zadania
# 1. Zaimplementuj wzorzec Memento
# 2. Stwórz historię transakcji na koncie z:
#    - `timestamp: datetime` - data i czas transakcji
#    - `amount: float` - kwota transakcji
# 3. Pozwól na wycofywanie (undo) transakcji
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie
@dataclass
class Account:
    balance: float = 0.0

    def deposit(self, amount: float) -> None:
        self.balance += amount

    def undo(self):
        raise NotImplementedError

# Run Doctests
run_doctests(verbose=True)