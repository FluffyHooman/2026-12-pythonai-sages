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
# 0. Użyj `myproject.myapp`
# 1. W widoku edycji admina dla modelu `myapp.Person`
# 2. Dodaj zestawy pól (fieldsets):
#    - None: `id`, `is_verified` (otwarty)
#    - 'Personal Information': `firstname`, `lastname`, `birthdate`, `gender` (otwarty)
#    - 'Contact Information': `email`, `phone`, `tax_number`, `image` (zwinięty)

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `admin.ModelAdmin`
# - `fieldsets = [...]`
# endregion

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)