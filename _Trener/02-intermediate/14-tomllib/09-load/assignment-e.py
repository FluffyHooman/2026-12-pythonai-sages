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

>>> assert sys.version_info >= (3, 11), \
'Python has an is invalid version; expected: `3.11` or newer.'

>>> imoen = get_stats('Imoen')
>>> assert imoen['character_class'] == 'Thief'
>>> assert imoen['race'] == 'Human'
>>> assert imoen['alignment'] == 'Neutral Good'
>>> assert imoen['strength'] == 9
>>> assert imoen['dexterity'] == 18
>>> assert imoen['constitution'] == 16
>>> assert imoen['intelligence'] == 17
>>> assert imoen['wisdom'] == 11
>>> assert imoen['charisma'] == 16

>>> minsc = get_stats('Minsc')
>>> assert minsc['character_class'] == 'Ranger'
>>> assert minsc['race'] == 'Human'
>>> assert minsc['alignment'] == 'Neutral Good'
>>> assert minsc['strength'] == 18
>>> assert minsc['dexterity'] == 15
>>> assert minsc['constitution'] == 15
>>> assert minsc['intelligence'] == 8
>>> assert minsc['wisdom'] == 6
>>> assert minsc['charisma'] == 9

>>> neera = get_stats('Neera')
>>> assert neera['character_class'] == 'Wild Mage'
>>> assert neera['race'] == 'Half-elf'
>>> assert neera['alignment'] == 'Chaotic Neutral'
>>> assert neera['strength'] == 11
>>> assert neera['dexterity'] == 17
>>> assert neera['constitution'] == 14
>>> assert neera['intelligence'] == 17
>>> assert neera['wisdom'] == 10
>>> assert neera['charisma'] == 11

>>> sarevok = get_stats('Sarevok')
>>> assert sarevok['character_class'] == 'Fighter'
>>> assert sarevok['race'] == 'Human'
>>> assert sarevok['alignment'] == 'Chaotic Evil'
>>> assert sarevok['strength'] == 18
>>> assert sarevok['dexterity'] == 17
>>> assert sarevok['constitution'] == 18
>>> assert sarevok['intelligence'] == 17
>>> assert sarevok['wisdom'] == 10
>>> assert sarevok['charisma'] == 15

>>> from pathlib import Path
>>> Path(FILE).unlink(missing_ok=True)
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
get_stats: Callable[[bytes], dict]

# endregion

# Importy
import tomllib

# Treść zadania
# 1. Plik `FILE` zawiera statystyki postaci z gry
# 2. Zdefiniuj funkcję `get_stats()`
#    - Parametr `character_name: str`, przykład: 'Sarevok'
#    - Zwraca `dict` ze statystykami postaci
# 3. Użyj `tomllib.load()`
# 4. Zwróć uwagę, że w grach pojęcie "statystyki postaci" dotyczy
#    wartości atrybutów bohatera gry, np. siła, zręczność, itp.
#    a nie "statystyki" w rozumieniu matematycznym
#    (tj. średnia, mediana, odchylenie standardowe)
# 5. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `open(filename, mode='rb')`
# - `import tomllib`
# - `tomllib.load()`
# endregion

# Dane wejściowe
FILE = '_temporary.toml'

with open(FILE, mode='wb') as file:
    file.write(b"""
[Imoen]
character_class = 'Thief'
race = 'Human'
alignment = 'Neutral Good'
strength = 9
dexterity = 18
constitution = 16
intelligence = 17
wisdom = 11
charisma = 16

[Minsc]
character_class = 'Ranger'
race = 'Human'
alignment = 'Neutral Good'
strength = 18
dexterity = 15
constitution = 15
intelligence = 8
wisdom = 6
charisma = 9

[Neera]
character_class = 'Wild Mage'
race = 'Half-elf'
alignment = 'Chaotic Neutral'
strength = 11
dexterity = 17
constitution = 14
intelligence = 17
wisdom = 10
charisma = 11

[Sarevok]
character_class = 'Fighter'
race = 'Human'
alignment = 'Chaotic Evil'
strength = 18
dexterity = 17
constitution = 18
intelligence = 17
wisdom = 10
charisma = 15
""")

# Twoje rozwiązanie
def get_stats(character_name):
    ...

# Run Doctests
run_doctests(verbose=True)