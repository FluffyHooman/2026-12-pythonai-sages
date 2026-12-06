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
# 0. Użyj `myproject.shop`
# 1. Stwórz endpoint `POST /api/v1/shop/product/`
# 2. Endpoint ma dodawać rekordy do bazy danych
# 3. Dane wejściowe:
#    - `name` - nazwa produktu
#    - `barcode` - kod kreskowy w formacie EAN-13
#    - `price` - cena produktu
# 4. Możesz użyć widoku bazującego na klasach lub na funkcjach
# 5. Ogranicz, aby tylko metoda GET była obsługiwana
# 6. Nie używaj `ninja`

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)