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

>>> isclass(Hero.IsDead)
True
>>> issubclass(Hero.IsDead, Exception)
True

>>> hero = Hero('Alice')
>>> hero.take_damage(1)

>>> try:
...     hero.take_damage(20)
... except hero.IsDead:
...     True
True
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
Hero: type

# endregion

# Treść zadania
# 1. Zmodyfikuj klasę `Hero`
# 2. Dodaj nowy wyjątek `IsDead` wewnątrz klasy `Hero`
# 3. Zmodyfikuj metodę `take_damage`
# 4. Jeżeli `health` jest równy lub mniejszy niż 0, podnieś `IsDead`
# 5. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `class`
# - `pass`
# - `raise`
# - `if`
# endregion

# Oczekiwany wynik
# >>> hero = Hero('Alice')
# >>> hero.take_damage(1)
# >>>
# >>> try:
# ...     hero.take_damage(20)
# ... except hero.IsDead:
# ...     True
# True

# Twoje rozwiązanie
class Hero:
    def __init__(self, name):
        self.name = name
        self.health = 10

    def take_damage(self, damage):
        self.health -= damage

# Run Doctests
run_doctests(verbose=True)