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
>>> from inspect import isclass

>>> assert isclass(Character), \
'Object `Character` has an invalid type; expected: `class`.'

>>> assert isclass(Fighter), \
'Object `Fighter` has an invalid type; expected: `class`.'

>>> assert isclass(WildMage), \
'Object `WildMage` has an invalid type; expected: `class`.'

>>> assert isclass(Ranger), \
'Object `Ranger` has an invalid type; expected: `class`.'

>>> assert isclass(Thief), \
'Object `Thief` has an invalid type; expected: `class`.'

>>> DATA = b'''
... [Imoen]
... character_class = 'Thief'
... race = 'Human'
... alignment = 'Neutral Good'
... strength = 9
... dexterity = 18
... constitution = 16
... intelligence = 17
... wisdom = 11
... charisma = 16
...
... [Minsc]
... character_class = 'Ranger'
... race = 'Human'
... alignment = 'Neutral Good'
... strength = 18
... dexterity = 15
... constitution = 15
... intelligence = 8
... wisdom = 6
... charisma = 9
...
... [Neera]
... character_class = 'Wild Mage'
... race = 'Half-elf'
... alignment = 'Chaotic Neutral'
... strength = 11
... dexterity = 17
... constitution = 14
... intelligence = 17
... wisdom = 10
... charisma = 11
...
... [Sarevok]
... character_class = 'Fighter'
... race = 'Human'
... alignment = 'Chaotic Evil'
... strength = 18
... dexterity = 17
... constitution = 18
... intelligence = 17
... wisdom = 10
... charisma = 15
... '''
>>>
>>> with open(FILE, mode='wb') as file:
...     file.write(DATA)
683

>>> imoen = Thief.from_toml(FILE, 'Imoen')
>>> assert type(imoen.character_class) is str
>>> assert type(imoen.race) is str
>>> assert type(imoen.alignment) is str
>>> assert type(imoen.stats) is Stats
>>> assert imoen.character_class == 'Thief'
>>> assert imoen.race == 'Human'
>>> assert imoen.alignment == 'Neutral Good'
>>> assert imoen.stats == Stats(strength=9, dexterity=18,
...                             constitution=16, intelligence=17,
...                             wisdom=11, charisma=16)

>>> minsc = Ranger.from_toml(FILE, 'Minsc')
>>> assert type(minsc.character_class) is str
>>> assert type(minsc.race) is str
>>> assert type(minsc.alignment) is str
>>> assert type(minsc.stats) is Stats
>>> assert minsc.character_class == 'Ranger'
>>> assert minsc.race == 'Human'
>>> assert minsc.alignment == 'Neutral Good'
>>> assert minsc.stats == Stats(strength=18, dexterity=15,
...                             constitution=15, intelligence=8,
...                             wisdom=6, charisma=9)

>>> neera = WildMage.from_toml(FILE, 'Neera')
>>> assert type(neera.character_class) is str
>>> assert type(neera.race) is str
>>> assert type(neera.alignment) is str
>>> assert type(neera.stats) is Stats
>>> assert neera.character_class == 'Wild Mage'
>>> assert neera.race == 'Half-elf'
>>> assert neera.alignment == 'Chaotic Neutral'
>>> assert neera.stats == Stats(strength=11, dexterity=17,
...                             constitution=14, intelligence=17,
...                             wisdom=10, charisma=11)

>>> sarevok = Fighter.from_toml(FILE, 'Sarevok')
>>> assert type(sarevok.character_class) is str
>>> assert type(sarevok.race) is str
>>> assert type(sarevok.alignment) is str
>>> assert type(sarevok.stats) is Stats
>>> assert sarevok.character_class == 'Fighter'
>>> assert sarevok.race == 'Human'
>>> assert sarevok.alignment == 'Chaotic Evil'
>>> assert sarevok.stats == Stats(strength=18, dexterity=17,
...                               constitution=18, intelligence=17,
...                               wisdom=10, charisma=15)

>>> remove(FILE)
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable, NamedTuple
Character: type
from_toml: Callable[[type, str, str], object]

# endregion

# Importy
import tomllib
from dataclasses import dataclass

# Treść zadania
# 1. Zmodyfikuj klasę `Character`
# 2. Zdefiniuj classmethod `from_toml()`:
#    - parametr `filename: str`, przykład: 'myfile.toml'
#    - parametr `name: str`, przykład: 'Sarevok'
#    - zwraca instancję klasy na której została wykonana
# 3. Zwróć uwagę, że w grach pojęcie "statystyki postaci" dotyczy
#    wartości atrybutów bohatera gry, np. siła, zręczność, itp.
#    a nie "statystyki" w rozumieniu matematycznym
#    (tj. średnia, mediana, odchylenie standardowe)
# 4. Użyj `open(filename, mode='rb')` do otwarcia pliku
# 5. Użyj `tomllib.load()` do wczytania pliku TOML
# 6. Uruchom doctesty - wszystkie muszą się powieść

# Przykład
# ```toml
# [Minsc]
# character_class = 'Ranger'
# race = 'Human'
# alignment = 'Neutral Good'
# strength = 18
# dexterity = 15
# constitution = 15
# intelligence = 8
# wisdom = 6
# charisma = 9
#
# [Sarevok]
# character_class = 'Fighter'
# race = 'Human'
# alignment = 'Chaotic Evil'
# strength = 18
# dexterity = 17
# constitution = 18
# intelligence = 17
# wisdom = 10
# charisma = 15
# ```

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `open(filename, mode='rb')`
# - `import tomllib`
# - `tomllib.load()`
# endregion

# Dane wejściowe
FILE = '_temporary.toml'

class Stats(NamedTuple):
    strength: int
    dexterity: int
    constitution: int
    intelligence: int
    wisdom: int
    charisma: int

# Oczekiwany wynik
# >>> minsc = Ranger.from_toml('myfile.toml', 'Minsc')
# >>>
# >>> minsc.character_class
# 'Ranger
# >>>
# >>> minsc.race
# 'Human'
#
# >>> minsc.alignment
# 'Neutral Good'
#
# >>> minsc.stats
# Stats(
#     strength=18,
#     dexterity=15,
#     constitution=15,
#     intelligence=8,
#     wisdom=6,
#     charisma=9,
# )

# Twoje rozwiązanie
@dataclass
class Character:
    character_class: str
    race: str
    alignment: str
    strength: int
    dexterity: int
    constitution: int
    intelligence: int
    wisdom: int
    charisma: int

    @property
    def stats(self) -> Stats:
        return Stats(
            strength=self.strength,
            dexterity=self.dexterity,
            constitution=self.constitution,
            intelligence=self.intelligence,
            wisdom=self.wisdom,
            charisma=self.charisma)

    @classmethod
    def from_toml(cls, filename: str, name: str):
        ...

class Fighter(Character):
    pass

class WildMage(Character):
    pass

class Ranger(Character):
    pass

class Thief(Character):
    pass

# Run Doctests
run_doctests(verbose=True)