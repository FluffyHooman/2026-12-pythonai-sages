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

>>> assert clean is not Ellipsis, \
'Variable `clean` has an invalid value; assign result of your program to it.'

>>> assert isfunction(clean), \
'Object `clean` must be a function'

>>> clean('ul.Mieszka II')
'Mieszka II'

>>> clean('UL. Zygmunta III WaZY')
'Zygmunta III Wazy'

>>> clean('  bolesława chrobrego ')
'Bolesława Chrobrego'

>>> clean('ul Jana III SobIESkiego')
'Jana III Sobieskiego'

>>> clean('\tul. Jana trzeciego Sobieskiego')
'Jana III Sobieskiego'

>>> clean('ulica Jana III Sobieskiego')
'Jana III Sobieskiego'

>>> clean('ULICA JANA III SOBIESKIEGO  ')
'Jana III Sobieskiego'

>>> clean('ULICA JANA III SOBIeskieGO')
'Jana III Sobieskiego'

>>> clean(' Jana 3 Sobieskiego  ')
'Jana III Sobieskiego'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
clean: Callable[[str], str]

# endregion

# Treść zadania
# 1. Zdefiniuj funkcję `clean`:
#    - parametr `text: str` (wymagany)
#    - zwraca `str` z oczyszczonym tekstem
# 2. Aby oczyścić tekst:
#    - Znormalizuj tekst
#    - Usuń niechciane białe znaki (np. \n, \t, spacje, twarde space, wiele spacji)
#    - Usuń niechciane znaki specjalne (np. !, @, #, $, %, ^, &, *, +, =, _, ', ")
#    - Usuń niechciane fragmenty (np. ul, ulica, os, osiedle, pl, plac, al, aleja)
#    - Zamień liczby (np. 3, 2, 1, trzeciego, drugiego, pierwszego) na liczby rzymskie (III, II, I)
#    - Sformatuj tekst (strip, zacznij od wielkiej litery)
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> clean('ul.Mieszka II')
# 'Mieszka II'
#
# >>> clean('UL. Zygmunta III WaZY')
# 'Zygmunta III Wazy'
#
# >>> clean('  bolesława chrobrego ')
# 'Bolesława Chrobrego'
#
# >>> clean('ul Jana III SobIESkiego')
# 'Jana III Sobieskiego'
#
# >>> clean('\tul. Jana trzeciego Sobieskiego')
# 'Jana III Sobieskiego'
#
# >>> clean('ulica Jana III Sobieskiego')
# 'Jana III Sobieskiego'
#
# >>> clean('ULICA JANA III SOBIESKIEGO  ')
# 'Jana III Sobieskiego'
#
# >>> clean('ULICA JANA III SOBIeskieGO')
# 'Jana III Sobieskiego'
#
# >>> clean(' Jana 3 Sobieskiego  ')
# 'Jana III Sobieskiego'

# Twoje rozwiązanie
def clean(text):
    return ...

# Run Doctests
run_doctests(verbose=True)