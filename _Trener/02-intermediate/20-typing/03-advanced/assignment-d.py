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

>>> import importlib
>>> from typing import get_type_hints
>>> module = importlib.import_module(__name__)
>>> annotations = get_type_hints(module)

>>> assert annotations['data'] == Literal['users', 'staff', 'admins']
"""
from doctest import testmod as run_doctests

# endregion

# Importy
from typing import Literal

# Treść zadania
# 1. Zadeklaruj typ dla zmiennej `data`
# 2. Typ musi pasować do wartości zdefiniowanych poniżej
# 3. Użyj typu `Literal`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie
data: ...

# Do not modify lines below
data = 'users'
data = 'staff'
data = 'admins'

# Run Doctests
run_doctests(verbose=True)