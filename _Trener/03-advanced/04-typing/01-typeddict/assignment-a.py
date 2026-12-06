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

>>> assert sys.version_info >= (3, 5), \
'Python has an is invalid version; expected: `3.5` or newer.'

>>> from typing import get_type_hints, is_typeddict
>>> assert is_typeddict(User), \
'Class `User` must be a `TypedDict`'

>>> get_type_hints(User)
{'firstname': <class 'str'>, 'lastname': <class 'str'>, 'age': <class 'int'>}

>>> data: User = {'firstname': 'Alice', 'lastname': 'Apricot', 'age': 30}
>>> data
{'firstname': 'Alice', 'lastname': 'Apricot', 'age': 30}

>>> data: User = User(**{'firstname': 'Alice', 'lastname': 'Apricot', 'age': 30})
>>> data
{'firstname': 'Alice', 'lastname': 'Apricot', 'age': 30}

>>> data: User = User(firstname='Alice', lastname='Apricot', age=30)
>>> data
{'firstname': 'Alice', 'lastname': 'Apricot', 'age': 30}
"""
from doctest import testmod as run_doctests

# endregion

# Importy
from typing import TypedDict

# Treść zadania
# 1. Zdefiniuj `User: TypedDict` z:
#    - `firstname: str`
#    - `lastname: str`
#    - `age: int`
# 2. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie
class User:
    ...

# Run Doctests
run_doctests(verbose=True)