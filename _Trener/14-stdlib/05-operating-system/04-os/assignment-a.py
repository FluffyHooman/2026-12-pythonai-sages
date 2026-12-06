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
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: float

# endregion

# Treść zadania
# 1. Sprawdź czy katalog "Python" już istnieje na pulpicie w Twoim systemie
# 2. Jeżeli nie istnieje to za pomocą `os.mkdir()` stwórz go w tym miejscu
# 3. Za pomocą `subprocess.call()` w tym katalogu stwórz plik `README.rst` i dodaj do niego tekst "Ehlo World"
# 4. Przeszukaj rekurencyjnie wszystkie katalogi na pulpicie
# 5. Znajdź wszystkie pliki `README` (z dowolnym rozszerzeniem)
# 6. Wyświetl ich zawartość za pomocą polecenia:
#    - `cat` (macOS, Linux)
#    - `type` (Windows)
# 7. Ścieżkę do powyższego pliku `README` skonstruuj za pomocą `os.path.join()`
# 8. Ścieżka ma być względna w stosunku do pliku, który aktualnie jest uruchamiany
# 9. Jeżeli po przeszukaniu całego Pulpitu rekurencyjnie skrypt nie znajdzie pliku `LICENSE.rst`, to ma rzucić informację `logging.critical()` i wyjść z kodem błędu `1`.
# 10. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - Gdyby był problem ze znalezieniem pliku, a ścieżka jest poprawna to zastosuj `shell=True`
# - `os.walk()`
# - `subprocess.run()`
# endregion

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)