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

>>> import sqlite3

>>> from pathlib import Path
>>> DATABASE = Path(__file__).parent.parent.parent / 'myproject' / 'db.sqlite3'
>>> SQL = 'SELECT date_joined FROM auth_user WHERE username="admin"'
>>>
>>> with sqlite3.connect(DATABASE) as db:
...     result = db.execute(SQL).fetchone()
>>>
>>> assert result is not None
"""
from doctest import testmod as run_doctests

# endregion

# Treść zadania
# 0. Użyj `myproject`
# 1. Stwórz superuser:
#    - username: `admin`
#    - email: `admin@example.com`
#    - password: `valid`
# 2. Omiń walidację hasła i stwórz użytkownika
# 3. Użyj `python manage.py createsuperuser`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# - `This password is too short. It must contain at least 8 characters.`
# - `Bypass password validation and create user anyway? [y/N]: y`
# - `Superuser created successfully`

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)