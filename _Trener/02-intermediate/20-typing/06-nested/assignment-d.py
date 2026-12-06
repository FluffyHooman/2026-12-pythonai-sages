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

>>> import importlib
>>> from typing import get_type_hints, get_origin

>>> module = importlib.import_module(__name__)
>>> annotations = get_type_hints(module)

>>> assert get_origin(annotations['data']) == list
>>> assert data == [
...     ('firstname', 'lastname', 'age'),
...     ('Alice', 'Apricot', 30),
...     ('Bob', 'Blackthorn', 31),
...     ('Carol', 'Corn', 32),
...     ('Dave', 'Durian', 33),
...     ('Eve', 'Elderberry', 34),
...     ('Mallory', 'Melon', 15),
... ], \
'Do not modify variable `data` value, just add type annotation'
"""
from doctest import testmod as run_doctests

# endregion

# Treść zadania
# 1. Dodaj adnotacje typów do zmiennej
# 2. Użyj jak najbardziej precyzyjnego typu
# 3. Uważaj, zadanie jest podobne do poprzedniego, ale teraz `data` zawiera nagłówek
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie
data = [
    ('firstname', 'lastname', 'age'),
    ('Alice', 'Apricot', 30),
    ('Bob', 'Blackthorn', 31),
    ('Carol', 'Corn', 32),
    ('Dave', 'Durian', 33),
    ('Eve', 'Elderberry', 34),
    ('Mallory', 'Melon', 15),
]

# Run Doctests
run_doctests(verbose=True)