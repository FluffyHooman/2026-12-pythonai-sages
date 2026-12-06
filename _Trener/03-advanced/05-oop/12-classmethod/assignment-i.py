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

>>> User('Alice', 'Apricot').to_csv()
'Alice,Apricot\\n'

>>> User.from_csv('Alice,Apricot\\n')
User(firstname='Alice', lastname='Apricot')

>>> Admin('Bob', 'Blackthorn').to_csv()
'Bob,Blackthorn\\n'

>>> Admin.from_csv('Bob,Blackthorn\\n')
Admin(firstname='Bob', lastname='Blackthorn')
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
CSVMixin: type
to_csv: Callable[[object], str]
from_csv: Callable[[type, str], object]

# endregion

# Importy
from dataclasses import dataclass

# Treść zadania
# 1. Zmodyfikuj klasę `CSVMixin`
# 2. Zdefiniuj metodę `.to_csv()`
#    - parametr: brak
#    - zwraca: str z wartościami atrybutów klasy oddzielonymi przecinkiem
#    - dodaj znak nowej linii `\n` na końcu linii (jest to standard POSIX)
# 3. Zdefiniuj classmethod `.from_csv()`
#    - parametr: `line: str`, przykład: 'Alice,Apricot\n'
#    - zwraca: instancję klasy na której została wykonana
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `CSVMixin.to_csv()` should add newline `\n` at the end of line
# - `CSVMixin.from_csv()` should remove newline `\n` at the end of line
# endregion

# Oczekiwany wynik
# >>> User('Alice', 'Apricot').to_csv()
# 'Alice,Apricot\n'
#
# >>> User.from_csv('Alice,Apricot\n')
# User(firstname='Alice', lastname='Apricot')

# Twoje rozwiązanie
class CSVMixin:
    def to_csv(self) -> str:
        ...

    @classmethod
    def from_csv(cls, line: str):
        ...

@dataclass
class User(CSVMixin):
    firstname: str
    lastname: str

@dataclass
class Admin(CSVMixin):
    firstname: str
    lastname: str

# Run Doctests
run_doctests(verbose=True)