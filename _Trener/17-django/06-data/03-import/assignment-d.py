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
from shop.models import Order, Customer, Product

# Treść zadania
# 0. Użyj `myproject.shop`
# 1. Zaimportuj dane z `DATA`
# 2. Wymagania niefunkcjonalne:
#    - Możesz użyć dowolnego modułu z biblioteki standardowej
#    - Możesz użyć Django
#    - Nie instaluj ani nie używaj dodatkowych pakietów

# Dane wejściowe
Order.objects.all().delete()

DATA = [
    {"customer": "alice@example.com", "product": "Sierra"},
    {"customer": "alice@example.com", "product": "Victor"},
    {"customer": "eve@example.org", "product": "Delta"},
    {"customer": "bob@example.com", "product": "November"},
    {"customer": "carol@example.com", "product": "Mike"},
    {"customer": "alice@example.com", "product": "Bravo"},
    {"customer": "alice@example.com", "product": "Kilo"},
    {"customer": "dave@example.org", "product": "Victor"},
    {"customer": "eve@example.org", "product": "Romeo"},
    {"customer": "eve@example.org", "product": "Whisky"},
    {"customer": "mallory@example.net", "product": "Zulu"},
    {"customer": "alice@example.com", "product": "Romeo"},
    {"customer": "dave@example.org", "product": "Romeo"},
    {"customer": "eve@example.org", "product": "Victor"},
    {"customer": "eve@example.org", "product": "Whisky"},
    {"customer": "bob@example.com", "product": "Whisky"},
    {"customer": "carol@example.com", "product": "Mike"},
    {"customer": "alice@example.com", "product": "November"},
    {"customer": "alice@example.com", "product": "Kilo"},
    {"customer": "dave@example.org", "product": "Bravo"},
    {"customer": "eve@example.org", "product": "X-Ray"},
    {"customer": "dave@example.org", "product": "Romeo"},
    {"customer": "eve@example.org", "product": "Victor"},
    {"customer": "eve@example.org", "product": "India"},
    {"customer": "bob@example.com", "product": "Juliet"},
    {"customer": "carol@example.com", "product": "Foxtrot"},
    {"customer": "dave@example.org", "product": "Victor"},
    {"customer": "eve@example.org", "product": "Romeo"},
    {"customer": "eve@example.org", "product": "Whisky"},
    {"customer": "mallory@example.net", "product": "Zulu"},
    {"customer": "alice@example.com", "product": "Alfa"},
    {"customer": "dave@example.org", "product": "Romeo"},
    {"customer": "eve@example.org", "product": "Quebec"},
]

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)