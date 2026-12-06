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

# Oczekiwane typy
Person: type[models.Model]

# endregion

# Importy
from django.db import models
from django.utils.translation import gettext_lazy as _

# Treść zadania
# 0. Użyj `myproject.myapp`
# 1. Stwórz model `Person`
# 2. Dodaj pole `lastname` jako `models.CharField`:
#    - verbose_name=_('Lastname')
#    - max_length=30
#    - null=False
#    - blank=False
#    - db_index=True
# 3. Dodaj metodę `__str__` która zwraca `lastname`
# 4. Dodaj klasę `Meta` z:
#    - app_label = 'myapp'
#    - verbose_name = _('Person')
#    - verbose_name_plural = _('People')
#    - ordering = ['lastname']
# 5. Użyj `gettext_lazy`
# 6. Uruchom `makemigrations`
# 7. Uruchom `migrate`

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `from django.utils.translation import gettext_lazy as _`
# endregion

# Oczekiwany wynik
# - `Create model Person`
# - `Applying myapp.0002_person_lastname... OK`

# Twoje rozwiązanie
class Person(models.Model):
    lastname = ...

# Run Doctests
run_doctests(verbose=True)