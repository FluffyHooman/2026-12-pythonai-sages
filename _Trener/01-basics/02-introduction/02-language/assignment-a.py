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

>>> assert python_executable
>>> assert python_version
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
python_executable: str
python_version: tuple
venv: str

# endregion

# Importy
import os
import sys

# Treść zadania
# 1. Stwórz plik `about_env.py`
# 2. Uruchom plik w swoim IDE
# 3. Gdzie Python jest zainstalowany?
# 4. Czy korzystasz z "venv"?
# 5. Upewnij się, że `venv` nie jest `None`
# 6. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
python_executable = sys.executable
python_version = tuple(sys.version_info)
venv = os.getenv("VIRTUAL_ENV")

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)