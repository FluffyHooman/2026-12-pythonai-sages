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

>>> import importlib
>>> from typing import get_type_hints
>>> module = importlib.import_module(__name__)
>>> annotations = get_type_hints(module)

>>> assert annotations['data'] == int | float
>>> assert data == 0.0, \
'Variable `data` was modified; do not change the value, just add type annotation.'
"""
from doctest import testmod as run_doctests

# endregion

# Treść zadania
# 1. Zadeklaruj typ dla zmiennej `data`
# 2. Typ musi pasować do wartości zdefiniowanych poniżej
# 3. Użyj notacji unii
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie
data: ...

# Do not modify lines below
data = 0
data = 0.0

# Run Doctests
run_doctests(verbose=True)