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
>>> from types import NoneType

>>> assert isclass(Animal), \
'Object `Animal` has an invalid type; expected: `class`.'

>>> assert isclass(Cat), \
'Object `Cat` has an invalid type; expected: `class`.'

>>> assert isclass(Dog), \
'Object `Dog` has an invalid type; expected: `class`.'

>>> CAT = {'english_name': 'Cat', 'latin_name': 'Felis catus'}
>>> cat = Cat.from_dict(CAT)
>>> assert type(cat.english_name) is str
>>> assert type(cat.latin_name) is str
>>> assert cat.english_name == 'Cat'

>>> assert cat.latin_name == 'Felis catus'

>>> DOG = {'english_name': 'Dog', 'latin_name': 'Canis familiaris'}
>>> dog = Dog.from_dict(DOG)
>>> assert type(dog.english_name) is str
>>> assert type(dog.latin_name) is str
>>> assert dog.english_name == 'Dog'

>>> assert dog.latin_name == 'Canis familiaris'

>>> PLATYPUS = {'english_name': 'Platypus'}
>>> platypus = Platypus.from_dict(PLATYPUS)
>>> assert type(platypus.english_name) is str
>>> assert type(platypus.latin_name) is NoneType
>>> assert platypus.english_name == 'Platypus'

>>> assert platypus.latin_name is None
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
Animal: type
from_dict: Callable[[type, dict[str,str]], object]

# endregion

# Treść zadania
# 1. Zmodyfikuj klasę `Animal`
# 2. Zdefiniuj classmethod `from_dict()`:
#    - parametr `data: dict[str,str]`, przykład: {'english_name': 'Cat', 'latin_name': 'Felis catus'}
#    - zwraca instancję klasy na której została wykonana
# 3. Pamiętaj, że `latin_name` jest opcjonalne i dla niektórych rekordów,
#    ta para klucz-wartość może nie istnieć w słowniku
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `dict.get()`
# endregion

# Oczekiwany wynik
# >>> data = {'english_name': 'Cat', 'latin_name': 'Felis catus'}
# >>> result = Cat.from_dict(data)
# >>>
# >>> result.english_name
# 'Cat'
# >>> result.latin_name
# 'Felis catus'

# Twoje rozwiązanie
class Animal:
    def __init__(self, english_name, latin_name):
        self.english_name = english_name
        self.latin_name = latin_name

    @classmethod
    def from_dict(cls, data: dict):
        ...

class Cat(Animal):
    pass

class Dog(Animal):
    pass

class Platypus(Animal):
    pass

# Run Doctests
run_doctests(verbose=True)