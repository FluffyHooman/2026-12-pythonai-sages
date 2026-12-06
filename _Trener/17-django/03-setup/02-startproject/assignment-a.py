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

>>> from pathlib import Path
>>> basedir = Path('myproject')

>>> assert basedir.exists()
>>> assert (basedir/'manage.py').exists()
>>> assert (basedir/'myproject'/'settings.py').exists()
>>> assert (basedir/'myproject'/'asgi.py').exists()
>>> assert (basedir/'myproject'/'wsgi.py').exists()
>>> assert (basedir/'myproject'/'urls.py').exists()
"""
from doctest import testmod as run_doctests

# endregion

# Treść zadania
# 1. Stwórz projekt `myproject`
# 2. Użyj `django-admin startproject ...`
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)