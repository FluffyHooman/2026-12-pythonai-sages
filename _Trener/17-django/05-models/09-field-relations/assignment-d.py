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
Address: type[models.Model]
Person: type[models.Model]

# endregion

# Importy
from django.db import models
from django.utils.translation import gettext_lazy as _

# Treść zadania
# 0. Użyj `myproject.myapp`
# 1. Dodaj model `Address` with fields:
#    - street: models.CharField, max_length=20, null=True, blank=True, default=None
#    - city: models.CharField, max_length=20, null=False, blank=False
#    - postcode: models.CharField, max_length=20, null=True, blank=True, default=None
#    - country: models.CharField, max_length=20, null=False, blank=False
# 2. W modelu `Address` dodaj pole `person` jako `models.ForeignKey`:
#    - verbose_name=_('Person')
#    - on_delete=models.CASCADE
#    - null=True
#    - blank=True
# 3. Użyj `gettext_lazy`
# 4. Uruchom `makemigrations`
# 5. Uruchom `migrate`

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `from django.utils.translation import gettext_lazy as _`
# endregion

# Dane wejściowe
class Address(models.Model):
    street = models.CharField(verbose_name=_('Street'), max_length=20, null=True, blank=True, default=None)
    city = models.CharField(verbose_name=_('City'), max_length=20, null=False, blank=False)
    postcode = models.CharField(verbose_name=_('Postcode'), max_length=20, null=True, blank=True, default=None)
    country = models.CharField(verbose_name=_('Country'), max_length=20, null=False, blank=False)

    def __str__(self):
        return f'{self.city}, {self.country}'

    class Meta:
        app_label = 'myapp'
        ordering = ['country', 'city']
        verbose_name = _('Address')
        verbose_name_plural = _('Addresses')

class Person(models.Model):
    groups = ...

# Oczekiwany wynik
# - `Add field person to address`
# - `Applying myapp.0027_address_person... OK`

# Twoje rozwiązanie
class Address(models.Model):
    person = ...

# Run Doctests
run_doctests(verbose=True)