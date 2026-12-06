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

>>> from pprint import pprint
>>> from random import seed
>>> seed(0)

>>> dragon = Dragon('Wawelski')
>>> result = dragon.copy()

>>> result.name
'Wawelski'

>>> result.health
74

>>> result.gold
98

>>> result.position
(0, 0)
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
Dragon: type
copy: Callable[[object], object]

# endregion

# Importy
from dataclasses import dataclass, field
from random import randint, seed

# Treść zadania
# 1. Stwórz klasę `Dragon`
# 2. Dragon ma atrybuty:
#    - `name: str`
#    - `position: tuple[int,int]` domyślnie `(0, 0)`
#    - `health: int` losowe od 50 do 100
#    - `gold: int` losowe od 1 do 100
#    - metodę `.copy()`
# 3. Metoda `.copy()` zwraca kolejnego `Dragon` z tymi samymi wartościami
# 4. Użyj `random.randint()` do generowania pseudolosowych liczb
# 5. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
seed(0)

# Twoje rozwiązanie
@dataclass
class Dragon:
    ...

# Run Doctests
run_doctests(verbose=True)