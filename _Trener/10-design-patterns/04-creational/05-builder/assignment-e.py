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

>>> result = (
...     Texture()
...     .with_file('img/dragon/alive.png')
...     .with_height(100)
...     .with_width(50)
...     .with_quality(75)
... )

>>> pprint(vars(result))
{'file': 'img/dragon/alive.png', 'height': 100, 'quality': 75, 'width': 50}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable

Texture: type
with_file: Callable[[object, str], object]
with_width: Callable[[object, int], object]
with_height: Callable[[object, int], object]
with_quality: Callable[[object, int], object]

# endregion

# Treść zadania
# 1. Stwórz klasę `Texture`
# 2. Użyj wzorca builder, aby ustawić:
#    - `file: str`
#    - `width: int` wartość większa niż 0
#    - `height: int` wartość większa niż 0
#    - `quality: int` od 1 do 100 procent
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie
class Texture:
    file: str
    width: int
    height: int
    quality: int

# Run Doctests
run_doctests(verbose=True)