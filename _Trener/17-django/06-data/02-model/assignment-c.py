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
Address: type

# endregion

# Importy
from django.db import models
from django.utils.translation import gettext_lazy as _

# Treść zadania
# 0. Użyj `myproject.shop`
# 1. Stwórz model `Address` dziedziczący po abstrakcyjnym `BaseModel` z polami:
#    - `customer` - relacja do `Customer` (foreign key)
#    - `type` - rodzaj adresu: rozliczeniowy, dostawy
#    - `street` - nazwa ulicy wraz z numerem domu i mieszkania
#    - `city` - miasto
#    - `postcode` - kod pocztowy
#    - `region` - województwo lub stan
#    - `country` - kraj
# 2. Wymagania niefunkcjonalne:
#    - Użyj projektu `myproject` i aplikacji `shop`
#    - Pamiętaj aby dodać `from .address import Address` w `myproject/shop/models/__init__.py`
#    - Każde pole musi mieć: `verbose_name`, `null`, `blank`, `default`
#    - Dodaj metodę `__str__` do modelu
#    - Zdefiniuj klasę `Meta` z: `app_label`, `verbose_name`, `verbose_name_plural`
#    - `Meta.app_label` musi być `shop` (małymi literami, bez użycia gettext_lazy tj. `_()`)
#    - Użyj `django.utils.translation.gettext_lazy`
#    - Wykonaj migracje i zaktualizuj bazę danych
#    - Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `from django.utils.translation import gettext_lazy as _`
# endregion

# Twoje rozwiązanie
class AddressType(models.TextChoices):
    ...

class Address(models.Model):
    ...

# Run Doctests
run_doctests(verbose=True)