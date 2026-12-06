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
# 0. Użyj `myproject.shop`
# 1. Dodaj locale middleware do `settings.MIDDLEWARE`
# 2. Stwórz katalog `locale` w każdej apce projektu `myproject`
# 3. Wygeneruj pliki językowe dla angielskiego (en) i polskiego (pl)
# 4. Przetłumacz pliki językowe wykorzystując LLM (np. GitHub Copilot)
# 5. Skompiluj pliki językowe
# 6. Zrestartuj serwer
# 7. Otwórz przeglądarkę na `http://localhost:8000/admin`
# 8. Zmień preferowany język w przeglądarce: angielski <-> polski

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `python manage.py makemessages -l en -l pl`
# - `python manage.py compilemessages`
# - `python manage.py runserver`
# endregion

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)