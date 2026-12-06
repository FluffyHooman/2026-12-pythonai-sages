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

>>> from random import seed; seed(0)
>>> from inspect import isclass

>>> assert isclass(Hero), \
'Object `Hero` has an invalid type; expected: `class`.'

>>> assert isclass(HealthMixin), \
'Object `HealthMixin` has an invalid type; expected: `class`.'

>>> assert isclass(PositionMixin), \
'Object `PositionMixin` has an invalid type; expected: `class`.'

>>> assert issubclass(Hero, HealthMixin)
>>> assert issubclass(Hero, PositionMixin)
>>> assert hasattr(HealthMixin, 'health'), \
'Object `HealthMixin` has an invalid attribute; expected: to have an attribute `health`.'

>>> assert hasattr(HealthMixin, 'is_alive'), \
'Object `HealthMixin` has an invalid attribute; expected: to have an attribute `is_alive`.'

>>> assert hasattr(HealthMixin, 'is_dead'), \
'Object `HealthMixin` has an invalid attribute; expected: to have an attribute `is_dead`.'

>>> assert hasattr(PositionMixin, 'position_x'), \
'Object `PositionMixin` has an invalid attribute; expected: to have an attribute `position_x`.'

>>> assert hasattr(PositionMixin, 'position_y'), \
'Object `PositionMixin` has an invalid attribute; expected: to have an attribute `position_y`.'

>>> assert hasattr(PositionMixin, 'position_set'), \
'Object `PositionMixin` has an invalid attribute; expected: to have an attribute `position_set`.'

>>> assert hasattr(PositionMixin, 'position_change'), \
'Object `PositionMixin` has an invalid attribute; expected: to have an attribute `position_change`.'

>>> assert hasattr(PositionMixin, 'position_get'), \
'Object `PositionMixin` has an invalid attribute; expected: to have an attribute `position_get`.'

>>> assert hasattr(Hero, 'HEALTH_MIN'), \
'Object `Hero` has an invalid attribute; expected: to have an attribute `HEALTH_MIN`.'

>>> assert hasattr(Hero, 'HEALTH_MAX'), \
'Object `Hero` has an invalid attribute; expected: to have an attribute `HEALTH_MAX`.'

>>> assert hasattr(Hero, 'health'), \
'Object `Hero` has an invalid attribute; expected: to have an attribute `health`.'

>>> assert hasattr(Hero, 'position_x'), \
'Object `Hero` has an invalid attribute; expected: to have an attribute `position_x`.'

>>> assert hasattr(Hero, 'position_y'), \
'Object `Hero` has an invalid attribute; expected: to have an attribute `position_y`.'

>>> assert hasattr(Hero, 'is_alive'), \
'Object `Hero` has an invalid attribute; expected: to have an attribute `is_alive`.'

>>> assert hasattr(Hero, 'is_dead'), \
'Object `Hero` has an invalid attribute; expected: to have an attribute `is_dead`.'

>>> assert hasattr(Hero, 'position_set'), \
'Object `Hero` has an invalid attribute; expected: to have an attribute `position_set`.'

>>> assert hasattr(Hero, 'position_change'), \
'Object `Hero` has an invalid attribute; expected: to have an attribute `position_change`.'

>>> assert hasattr(Hero, 'position_get'), \
'Object `Hero` has an invalid attribute; expected: to have an attribute `position_get`.'

>>> watney = Hero()
>>> watney.is_alive()
True
>>> watney.position_set(x=1, y=2)
>>> watney.position_change(left=1, up=2)
>>> watney.position_get()
(0, 0)
>>> watney.position_change(right=1, down=2)
>>> watney.position_get()
(1, 2)
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
HealthMixin: type
PositionMixin: type
Hero: type

# endregion

# Importy
from typing import ClassVar
from dataclasses import dataclass
from random import randint

# Treść zadania
# 1. Zrefaktoruj klasę `Hero` aby użyć wielodziedziczenia
# 2. Nazwij klasy domieszkowe: `HealthMixin` i `PositionMixin`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie
@dataclass
class Hero:
    HEALTH_MIN: ClassVar[int] = 10
    HEALTH_MAX: ClassVar[int] = 20
    health: int = 0
    position_x: int = 0
    position_y: int = 0

    def position_set(self, x: int, y: int) -> None:
        self.position_x = x
        self.position_y = y

    def position_change(self, right=0, left=0, down=0, up=0):
        x = self.position_x + right - left
        y = self.position_y + down - up
        self.position_set(x, y)

    def position_get(self) -> tuple:
        return self.position_x, self.position_y

    def __post_init__(self) -> None:
        self.health = randint(self.HEALTH_MIN, self.HEALTH_MAX)

    def is_alive(self) -> bool:
        return self.health > 0

    def is_dead(self) -> bool:
        return self.health <= 0

# Run Doctests
run_doctests(verbose=True)