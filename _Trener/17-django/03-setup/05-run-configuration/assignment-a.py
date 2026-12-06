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

# Treść zadania
# 1. Stwórz w swoim IDE `Run Configuration`:
#    - add new configuration: `Python`
#    - name: `runserver`
#    - script: `manage.py`
#    - parameters: `runserver`
#    - working directory: `myproject`
#    - environment variables: `DEBUG=1`
# 2. Uruchom konfigurację `runserver`
# 3. Oczekiwany rezultat: "Starting development server at http://127.0.0.1:8000/"
# 4. Uruchom Doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - If port is blocked (you don't have the permission), use port 20_000
# endregion

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)