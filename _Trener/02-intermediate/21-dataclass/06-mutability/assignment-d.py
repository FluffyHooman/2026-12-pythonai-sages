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
>>> from random import seed; seed(0)

>>> assert isclass(Hero), \
'Object `Hero` has an invalid type; expected: `class`.'

>>> assert hasattr(Hero, '__annotations__'), \
'Object `Hero` has an invalid attribute; expected: to have an attribute `__annotations__`.'

>>> assert 'name' in Hero.__dataclass_fields__
>>> assert 'health' in Hero.__dataclass_fields__

>>> warrior = Hero('Warrior')
>>> assert warrior.name == 'Warrior'

>>> assert warrior.health == 74

>>> mage = Hero('Mage')
>>> assert mage.name == 'Mage'

>>> assert mage.health == 98

>>> rouge = Hero('Rouge')
>>> assert rouge.name == 'Rouge'

>>> assert rouge.health == 76

>>> cleric = Hero('Cleric')
>>> assert cleric.name == 'Cleric'

>>> assert cleric.health == 52
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
Hero: type
name: str
health: int

# endregion

# Importy
from dataclasses import dataclass, field
from random import randint

# Treść zadania
# 1. Stwórz klasę `Hero`, z atrybutami:
#    - `name: str` (wymagane)
#    - `health: int` (opcjonalne), domyślnie: randint(50, 100)
# 2. Atrybuty mają być ustawiane przy inicjalizacji z parametrów konstruktora
# 3. Uniknij problemu mutowalnych parametrów
# 4. Użyj funkcji `randint()` z biblioteki `random`
# 5. Użyj `dataclass`
# 6. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `field(default_factory=lambda:...)`
# endregion

# Twoje rozwiązanie
@dataclass
class Hero:
    ...

# Run Doctests
run_doctests(verbose=True)