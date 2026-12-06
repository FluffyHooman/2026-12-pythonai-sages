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

>>> assert isclass(User), \
'Object `User` has an invalid type; expected: `class`.'

>>> assert hasattr(User, '__init__'), \
'Object `User` has an invalid attribute; expected: to have an attribute `__init__`.'

>>> alice = User('Alice', 'Apricot')
>>> vars(alice)
{'firstname': 'Alice', 'lastname': 'Apricot'}

>>> bob = User(firstname='Bob', lastname='Blackthorn')
>>> vars(bob)
{'firstname': 'Bob', 'lastname': 'Blackthorn'}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
User: type
__init__: Callable[[object], None]
firstname: str
lastname: str

# endregion

# Treść zadania
# 1. Zmodyfikuj klasę `User`:
#    - Zdefiniuj metodę inicjalizacyjną z parametrami `firstname` i `lastname`
#    - Metoda powinna ustawić atrybut `firstname` na wartość parametru `firstname`
#    - Metoda powinna ustawić atrybut `lastname` na wartość parametru `lastname`
# 2. Wymagania niefunkcjonalne:
#    - Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> alice = User('Alice', 'Apricot')
# >>> vars(alice)
# {'firstname': 'Alice', 'lastname': 'Apricot'}

# Twoje rozwiązanie
class User:
    ...

# Run Doctests
run_doctests(verbose=True)