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

>>> from inspect import isfunction

>>> assert isfunction(abspath), \
'Create abspath() function'

>>> assert isfunction(abspath(lambda: ...)), \
'abspath() should take function as an argument'

>>> @abspath
... def read(path):
...     return str(path)

>>> current_dir = str(Path().cwd())
>>> read('myfile.txt').startswith(current_dir)
True
>>> read('myfile.txt').endswith('myfile.txt')
True
>>> read('/home/myuser/myfile.txt')
'/home/myuser/myfile.txt'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
abspath: Callable[[Callable], Callable]

# endregion

# Importy
from pathlib import Path

# Treść zadania
# 1. Ścieżka bezwzględna jest gdy `path` zaczyna się od `current_directory`
# 2. Stwórz funkcję dekorator `abspath`
# 3. Jeżeli `path` jest względne, to `abspath` zamieni ją na bezwzględną
# 4. Jeżeli `path` jest bezwzględna, to `abspath` nie będzie jej modyfikował
# 5. Uwaga: jeżeli korzystasz z systemu operacyjnego Windows,
#    to jeden z doctestów (ścieżki bezwzględnej) może nie przejść pomyślnie
# 6. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `Path(filename).absolute()`
# endregion

# Oczekiwany wynik
# >>> @abspath
# ... def read(path):
# ...     return str(path)
#
# >>> read('myfile.txt')
# >>> read('/home/myuser/myfile.txt')

# Twoje rozwiązanie

# Run Doctests
run_doctests(verbose=True)