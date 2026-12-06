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

>>> polish = Translation(Polish())
>>> english = Translation(English())
>>> spanish = Translation(Spanish())

>>> polish.hello()
'Cześć'
>>> polish.goodbye()
'Do widzenia'

>>> english.hello()
'Hello'
>>> english.goodbye()
'Goodbye'

>>> spanish.hello()
'Buenos Días'
>>> spanish.goodbye()
'Adiós'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
Translation: type
Language: type
Polish: type
English: type
Spanish: type

# endregion

# Importy
from enum import Enum

# Treść zadania
# 1. Zmodyfikuj klasę `Translation`
# 2. Zaimplementuj wzorzec State
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie
class Language(Enum):
    POLISH = 'pl'
    ENGLISH = 'en'
    SPANISH = 'es'

class Translation:
    language: Language

    def __init__(self, language: Language):
        self.language = language

    def hello(self) -> str:
        if self.language is Language.POLISH:
            return 'Cześć'
        elif self.language is Language.ENGLISH:
            return 'Hello'
        elif self.language is Language.SPANISH:
            return 'Buenos Días'
        else:
            return 'Unknown language'

    def goodbye(self) -> str:
        if self.language is Language.POLISH:
            return 'Do widzenia'
        elif self.language is Language.ENGLISH:
            return 'Goodbye'
        elif self.language is Language.SPANISH:
            return 'Adiós'
        else:
            return 'Unknown language'

# Run Doctests
run_doctests(verbose=True)