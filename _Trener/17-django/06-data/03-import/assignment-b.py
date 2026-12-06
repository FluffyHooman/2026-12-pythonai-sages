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
import os;

os.environ['DJANGO_SETTINGS_MODULE'] = 'myproject.settings'
import django;

django.setup()
from shop.models import Customer

# Treść zadania
# 0. Użyj `myproject.shop`
# 1. Zaimportuj dane z `DATA`
# 2. Wymagania niefunkcjonalne:
#    - Możesz użyć dowolnego modułu z biblioteki standardowej
#    - Możesz użyć Django
#    - Nie instaluj ani nie używaj dodatkowych pakietów

# Dane wejściowe
Customer.objects.all().delete()

DATA = [
    {
        "firstname": "Alice",
        "lastname": "Apricot",
        "birthdate": "2001-01-11",
        "gender": "female",
        "tax_number": "777-286-18-01",
        "email": "alice@example.com",
        "phone": "+1 (234) 555-0000"
    },
    {
        "firstname": "Bob",
        "lastname": "Blackthorn",
        "birthdate": "2002-02-12",
        "gender": "male",
        "tax_number": "777-286-18-02",
        "email": "bob@example.com",
        "phone": "+1 (234) 555-0001"
    },
    {
        "firstname": "Carol",
        "lastname": "Corn",
        "birthdate": "2003-03-13",
        "gender": "female",
        "tax_number": "777-286-18-03",
        "email": "carol@example.com",
        "phone": "+1 (234) 555-0010"
    },
    {
        "firstname": "Dave",
        "lastname": "Durian",
        "birthdate": "2004-04-14",
        "gender": "male",
        "tax_number": "777-286-18-04",
        "email": "dave@example.org",
        "phone": "+1 (234) 555-0011"
    },
    {
        "firstname": "Eve",
        "lastname": "Elderberry",
        "birthdate": "2005-05-15",
        "gender": "female",
        "tax_number": "777-286-18-05",
        "email": "eve@example.org",
        "phone": "+1 (234) 555-0100"
    },
    {
        "firstname": "Mallory",
        "lastname": "Melon",
        "birthdate": "",
        "gender": "",
        "tax_number": "",
        "email": "mallory@example.net",
        "phone": ""
    }
]

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)