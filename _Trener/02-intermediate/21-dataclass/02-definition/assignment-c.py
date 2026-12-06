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
>>> from dataclasses import _FIELD_CLASSVAR

>>> assert isclass(User), \
'Object `User` has an invalid type; expected: `class`.'

>>> assert hasattr(User, '__annotations__'), \
'Class `User` has an invalid attribute; expected: to have an attribute `__annotations__`.'

>>> assert hasattr(User, '__dataclass_fields__'), \
'Class `User` has an invalid attribute; expected: to have an attribute `__dataclass_fields__`.'

>>> fields = User.__dataclass_fields__
>>> assert 'age' in fields
>>> assert 'AGE_MIN' in fields
>>> assert 'AGE_MAX' in fields

>>> assert fields['AGE_MIN']._field_type is _FIELD_CLASSVAR
>>> assert fields['AGE_MAX']._field_type is _FIELD_CLASSVAR
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
User: type
age: int
AGE_MIN: ClassVar[int]
AGE_MAX: ClassVar[int]

# endregion

# Importy
from typing import ClassVar
from dataclasses import dataclass

# Treść zadania
# 1. Zdefiniuj klasę User z polami klasowymi:
#    - zmienną instancji `age: int` (bez domyślnej wartości)
#    - zmienną klasy `AGE_MIN: int` z domyślną wartością `0`
#    - zmienną klasy `AGE_MAX: int` z domyślną wartością `130`
# 2. Użyj `dataclass`
# 3. Użyj `typing`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie
@dataclass
class User:
    firstname: str
    lastname: str
    ...

# Run Doctests
run_doctests(verbose=True)