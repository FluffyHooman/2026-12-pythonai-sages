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

>>> from os import remove
>>> from inspect import isclass, ismethod

>>> assert isclass(File), \
'Object `File` has an invalid type; expected: `class`.'

>>> assert hasattr(File, 'append'), \
'Object `File` has an invalid attribute; expected: to have an attribute `append`.'

>>> assert hasattr(File, '__enter__'), \
'Object `File` has an invalid attribute; expected: to have an attribute `__enter__`.'

>>> assert hasattr(File, '__exit__'), \
'Object `File` has an invalid attribute; expected: to have an attribute `__exit__`.'

>>> assert ismethod(File(None).append)
>>> assert ismethod(File(None).__enter__)
>>> assert ismethod(File(None).__exit__)

>>> with File('_temporary.txt') as file:
...    file.append('One')
...    file.append('Two')

>>> open('_temporary.txt').read()
'One\\nTwo\\n'

>>> remove('_temporary.txt')
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable, Any
File: type
__init__: Callable[[object, str], None]
__enter__: Callable[[object], object]
__exit__: Callable[[object, Any, Any, Any], None]

# endregion

# Treść zadania
# 1. Stwórz klasę `File` z parametrem: `filename: str`
# 2. `File` ma implementować protokół Context Manager
# 3. `File` buforuje linie dodawane za pomocą metody `File.append(text: str)`
# 4. Na wyjściu z bloku `with`, klasa `File`:
#    - Tworzy plik (jeżeli nie istnieje)
#    - Otwiera plik
#    - Zapisuje bufor do pliku
#    - Czyści bufor
#    - Zamyka plik
# 5. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - Append newline character (`\n`) before adding to buffer
# endregion

# Oczekiwany wynik
# >>> with File('_temporary.txt') as file:
# ...    file.append('One')
# ...    file.append('Two')
#
# >>> open('_temporary.txt').read()
# 'One\\nTwo\\n'

# Twoje rozwiązanie
class File:
    ...

# Run Doctests
run_doctests(verbose=True)