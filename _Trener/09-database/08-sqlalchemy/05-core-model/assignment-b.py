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

>>> assert sys.version_info >= (3, 9), \
'Python has an is invalid version; expected: `3.9` or newer.'

>>> assert 'Watney' in vars(watney).values()
>>> assert 'USA' in vars(watney).values()
>>> assert '1969-07-21' in vars(watney).values()
>>> assert 'NASA' in vars(nasa).values()
>>> assert 'USA' in vars(nasa).values()
>>> assert '1958-07-29' in vars(nasa).values()
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
watney: object
nasa: object

# endregion

# Importy
from dataclasses import dataclass

# Treść zadania
# 1. Stwórz odpowiednie klasy aby zamodelować dane:
#    - Watney, USA, 1969-07-21
#    - NASA, USA, 1958-07-29
# 2. Stwórz instancje (watney, nasa) wypełniając je danymi
# 3. Wymagania niefunkcjonalne:
#    - Użyj SQLAlchemy ORM do stworzenia modeli
#    - Nie konwertuj danych, tylko je zamodeluj
#    - Możesz użyć dowolnego modułu z biblioteki standardowej
#    - Możesz użyć SQLAlchemy i Alembic
#    - Nie instaluj ani nie używaj dodatkowych pakietów
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie
watney = ...
nasa = ...

# Run Doctests
run_doctests(verbose=True)