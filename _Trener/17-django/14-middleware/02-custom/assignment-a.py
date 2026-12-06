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

>>> assert sys.version_info >= (3, 12), \
'Python has an is invalid version; expected: `3.12` or newer.'
"""
from doctest import testmod as run_doctests

# endregion

# Treść zadania
# 0. Użyj `myproject.myproject`
# 1. Stwórz plik `myproject/middleware.py`
# 2. Stwórz middleware `Debug`, który:
#    - loguje na konsoli wszystkie requesty HTTP
#    - loguje na konsoli wszystkie response'y HTTP
#    - loguje na konsoli czas przetwarzania od requestu do response'a
# 3. Dodaj middleware do `settings.MIDDLEWARE`

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `Middleware.__init__(self, get_response)`
# - `Middleware.__call__(self, request)`
# - `time.time()`
# - `duration = stop - start`
# endregion

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)