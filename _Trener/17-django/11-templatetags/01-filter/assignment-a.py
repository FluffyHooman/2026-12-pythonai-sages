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

# Importy
import os; os.environ['DJANGO_SETTINGS_MODULE'] = 'myproject.settings'
import django; django.setup()

# Treść zadania
# 0. Użyj `myproject.shop`
# 1. Stwórz własny filtr szablonów `myreplace`
# 2. Filtr przyjmuje dwa parametry: `value` oraz `replace`
# 3. Zwraca wartość `value` z zamienionym tekstem `replace` na `***`
# 4. Zarejestruj tag szablonu i użyj go w szablonie `product-detail.html`

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)