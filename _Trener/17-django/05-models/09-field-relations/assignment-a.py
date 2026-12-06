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
# 1. Stwórz model `Phone` z polami:
#    - `country_code`: CharField, verbose_name=_('Country Code'), max_length=4, null=False, blank=False
#    - `phone_number`: CharField, verbose_name=_('Phone Number'), max_length=10, null=False, blank=False
#    - add class `Meta`with: app_label='myapp', verbose_name=_('Phone'), verbose_name_plural=_('Phones')
#    - add `__str__` method returning `f'{self.number}'`
# 2. Zmień model `Person`
# 3. Dodaj pole `phone` jako `models.OneToOneField`:
#    - verbose_name=_('Phone number')
#    - to='myapp.Phone'
#    - null=True
#    - blank=True
#    - default=None
# 4. Użyj `gettext_lazy`
# 5. Uruchom `makemigrations`
# 6. Uruchom `migrate`

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `from django.utils.translation import gettext_lazy as _`
# endregion

# Oczekiwany wynik
# - `Add field phone to person`
# - `Applying myapp.0024_person_phone... OK`

# Twoje rozwiązanie
class Phone(models.Model):
    number = ...

class Person(models.Model):
    phone = ...

# Run Doctests
run_doctests(verbose=True)