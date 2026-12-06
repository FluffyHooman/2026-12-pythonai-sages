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
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db import models
from django.utils.translation import gettext_lazy as _

# Treść zadania
# 0. Użyj `myproject.myapp`
# 1. Zmień model `Person`
# 2. Dodaj pole `salary` jako `models.DecimalField`:
#    - verbose_name=_('Salary')
#    - max_digits=12
#    - decimal_places=2
#    - validators=[MinValueValidator(0.0), MaxValueValidator(999_999.99)]
#    - null=True
#    - blank=True
#    - default=None
#    - help_text=_('USD per year')
# 3. Użyj `gettext_lazy`
# 4. Uruchom `makemigrations`
# 5. Uruchom `migrate`

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `from django.utils.translation import gettext_lazy as _`
# - `from django.core.validators import MinValueValidator, MaxValueValidator`
# endregion

# Oczekiwany wynik
# - `Add field salary to person`
# - `Applying myapp.0011_person_salary... OK`

# Twoje rozwiązanie
class Person(models.Model):
    salary = ...

# Run Doctests
run_doctests(verbose=True)