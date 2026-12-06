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
Gender: type
Customer: type

# endregion

# Importy
from django.core.validators import MinLengthValidator
from django.db import models
from django.utils.translation import gettext_lazy as _

# Treść zadania
# 0. Użyj `myproject.shop`
# 1. Stwórz abstrakcyjny model `BaseModel`:
#    - `uuid` - pole UUID (automatycznie generuje UUID4 przy tworzeniu)
#    - `created_at` - data i czas utworzenia (automatycznie ustawiane przy tworzeniu)
#    - `modified_at` - data i czas ostatniej modyfikacji (automatycznie ustawiane przy modyfikacji)
# 2. Wymagania niefunkcjonalne:
#    - Użyj projektu `myproject` i aplikacji `shop`
#    - Pamiętaj aby dodać `from .abstract import BaseModel` w `myproject/shop/models/__init__.py`
#    - Każde pole musi mieć: `verbose_name`, `null`, `blank`, `default`
#    - Zdefiniuj klasę `Meta` z: `abstract`
#    - Użyj `django.utils.translation.gettext_lazy`
#    - Wykonaj migracje i zaktualizuj bazę danych
#    - Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `from django.utils.translation import gettext_lazy as _`
# - `django.db.models.UUIDField`
# - `django.db.models.DateTimeField`
# - `uuid.uuid4`
# - `Meta.abstract = True`
# - `auto_now_add=True`
# - `auto_now=True`
# endregion

# Twoje rozwiązanie
class Gender(models.TextChoices):
    ...

class Customer(models.Model):
    ...

# Run Doctests
run_doctests(verbose=True)