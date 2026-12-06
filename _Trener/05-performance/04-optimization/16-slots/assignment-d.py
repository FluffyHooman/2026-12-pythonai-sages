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

>>> class User:
...     __slots__ = ('firstname', 'lastname')
...
...     def __init__(self, firstname, lastname):
...         self.firstname = firstname
...         self.lastname = lastname
>>>
>>>
>>> obj = User(firstname='Alice', lastname='Apricot')
>>> result = myvars(obj)

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is dict, \
'Variable `result` has an invalid type; expected: `dict`.'

>>> assert len(result) == 2, \
'Variable `result` has an invalid length; expected: `2`.'

>>> assert all(type(x) is str for x in result.keys()), \
'Variable `result.keys()` has elements of an invalid type; all items should be: `str`.'

>>> assert all(type(x) is str for x in result.values()), \
'Variable `result.values()` has elements of an invalid type; all items should be: `str`.'

>>> result
{'firstname': 'Alice', 'lastname': 'Apricot'}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable, Any
myvars: Callable[[object], dict[str,Any]]

# endregion

# Treść zadania
# 1. Zdefiniuj funkcję `myvars(obj) -> dict` przyjmującą instancję ze slotami
# 2. Funkcja powinna zwracać podobny wynik do `vars()`, np:
#    {'firstname':'Alice', 'lastname':'Apricot'}
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie
def myvars(obj) -> dict:
    ...

# Run Doctests
run_doctests(verbose=True)