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

>>> assert 'result' in globals(), \
'Variable `result` is not defined; assign result of your program to it.'

>>> assert result is not Ellipsis, \
'Variable `result` has an invalid value; assign result of your program to it.'

>>> assert type(result) is str, \
'Variable `result` has an invalid type; expected: `str`.'

>>> from pprint import pprint

>>> result.startswith('SELECT ')
True
>>> result.endswith(' FROM "shop_customer"')
True

>>> pprint(result)
('SELECT "shop_customer"."id", "shop_customer"."uuid", '
 '"shop_customer"."created_user_id", "shop_customer"."created_date", '
 '"shop_customer"."modified_user_id", "shop_customer"."modified_date", '
 '"shop_customer"."is_deleted", "shop_customer"."comment", '
 '"shop_customer"."firstname", "shop_customer"."lastname", '
 '"shop_customer"."birthdate", "shop_customer"."gender", '
 '"shop_customer"."tax_number", "shop_customer"."email", '
 '"shop_customer"."phone", "shop_customer"."image", '
 '"shop_customer"."is_verified" FROM "shop_customer"')
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: str

# endregion

# Importy
import os; os.environ['DJANGO_SETTINGS_MODULE'] = 'myproject.settings'
import django; django.setup()
from shop.models import Customer

# Treść zadania
# 0. Użyj `myproject.shop`
# 1. Zdefiniuj zmienną `result` z zapytaniem SQL dla:
#    Wybierz wszystkich klientów
# 2. Rezultat powinien być jako `str` ze zapytaniem SQL (SELECT ... FROM ...)

# Przykład
# >>> result
# ('SELECT "shop_customer"."id", "shop_customer"."is_verified", '
#  '"shop_customer"."firstname", "shop_customer"."lastname", '
#  '"shop_customer"."birthdate", "shop_customer"."gender", '
#  '"shop_customer"."email", "shop_customer"."phone", '
#  '"shop_customer"."tax_number", "shop_customer"."image" FROM "shop_customer"')

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `.all()`
# - `.query`
# endregion

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)