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
from django.contrib import admin

# Treść zadania
# 0. Użyj `myproject.myapp`
# 1. Stwórz klasę `BaseAdmin` admin
# 2. W `get_list_display()` dodaj pole `is_deleted` tylko dla superużytkowników
# 3. W `get_queryset()` odfiltruj usunięte obiekty dla nie-superużytkowników
# 4. W `delete_model()` ustaw `is_deleted` na `True` zamiast usuwania

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `admin.ModelAdmin`
# endregion

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)