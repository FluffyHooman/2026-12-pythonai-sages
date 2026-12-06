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

>>> run()
>>> run(1)
>>> run(a=1)
>>> run(1, 2)
>>> run(a=1, b=2)
>>> run(1, b=2)
>>> run(1, 2, 3)
>>> run(1, 2, c=3)
>>> run(1, b=2, c=3)
>>> run(a=1, b=2, c=3)
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
run: Callable[[...], None]

# endregion

# Treść zadania
# 1. Zdefiniuj wariadyczną funkcję `run()`,
#    która przyjmuje nieskończoną liczbę pozycyjnych i nazwanych argumentów
# 2. Funkcja nic nie robi (pass)
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `*args`
# - `**kwargs`
# endregion

# Oczekiwany wynik
# >>> run()
# >>> run(1)
# >>> run(a=1)
# >>> run(1, 2)
# >>> run(a=1, b=2)
# >>> run(1, 2, 3)
# >>> run(1, 2, c=3)
# >>> run(a=1, b=2, c=3)

# Twoje rozwiązanie
def run():
    pass

# Run Doctests
run_doctests(verbose=True)