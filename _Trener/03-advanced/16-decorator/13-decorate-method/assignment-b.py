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

>>> from inspect import isfunction

>>> assert isfunction(if_alive), \
'Create if_alive() function'

>>> assert isfunction(if_alive(lambda: ...)), \
'if_alive() should take method as an argument'

>>> class Hero:
...    def __init__(self, name):
...        self.name = name
...        self.current_health = 100
...
...    @if_alive
...    def make_damage(self):
...        return 10

>>> hero = Hero('Mark Watney')
>>> hero.make_damage()
10
>>> hero.current_health = -10
>>> hero.make_damage()
Traceback (most recent call last):
RuntimeError: Hero is dead and cannot make damage
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
if_alive: Callable[[Callable], Callable]

# endregion

# Treść zadania
# 1. Stwórz dekorator metody `if_alive`
# 2. Dekorator pozwoli na wykonanie metody `make_damage`,
#    tylko gdy `current_health` jest większe niż 0
# 3. Gdy `current_health` jest mniejsze lub równe 0
#    podnieś wyjątek `RuntimeError` z komunikatem:
#    "Hero is dead and cannot make damage"
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie
def if_alive(method):
    def wrapper(hero, *args, **kwargs):
        return method(hero, *args, **kwargs)
    return wrapper

# Run Doctests
run_doctests(verbose=True)