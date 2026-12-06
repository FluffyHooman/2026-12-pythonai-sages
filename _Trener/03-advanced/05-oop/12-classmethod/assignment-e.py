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

>>> from inspect import isclass

>>> assert isclass(Movie), \
'Object `Movie` has an invalid type; expected: `class`.'

>>> assert isclass(ScienceFiction), \
'Object `ScienceFiction` has an invalid type; expected: `class`.'

>>> assert isclass(History), \
'Object `History` has an invalid type; expected: `class`.'

>>> assert isclass(Adventure), \
'Object `Adventure` has an invalid type; expected: `class`.'

>>> MARTIAN = '{"title":"Martian","director":"Ridley Scott"}'
>>> martian = ScienceFiction.from_json(MARTIAN)
>>> assert type(martian.title) is str
>>> assert type(martian.director) is str
>>> assert martian.title == 'Martian'
>>> assert martian.director == 'Ridley Scott'

>>> DUNE = '{"title":"Dune","director":"Denis Villeneuve"}'
>>> dune = Adventure.from_json(DUNE)
>>> assert type(dune.title) is str
>>> assert type(dune.director) is str
>>> assert dune.title == 'Dune'
>>> assert dune.director == 'Denis Villeneuve'

>>> RIGHT_STUFF = '{"title":"The Right Stuff","director":"Philip Kaufman"}'
>>> right_stuff = History.from_json(RIGHT_STUFF)
>>> assert type(right_stuff.title) is str
>>> assert type(right_stuff.director) is str
>>> assert right_stuff.title == 'The Right Stuff'
>>> assert right_stuff.director == 'Philip Kaufman'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
Movie: type
from_json: Callable[[type, str], object]

# endregion

# Importy
import json

# Treść zadania
# 1. Zmodyfikuj klasę `Movie`
# 2. Define classmethod `from_json()`:
#    - parametr `string: str`, przykład: '{"title":"Martian","director":"Ridley Scott"}'
#    - zwraca instancję klasy na której została wykonana
# 3. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `json.loads()`
# endregion

# Oczekiwany wynik
# >>> data = '{"title":"Martian","director":"Ridley Scott"}'
# >>> result = ScienceFiction.from_json(data)
# >>>
# >>> result.title
# 'Martian'
# >>>
# >>> result.director
# 'Ridley Scott'

# Twoje rozwiązanie
class Movie:
    def __init__(self, title, director):
        self.title = title
        self.director = director

    @classmethod
    def from_json(cls, string: str):
        ...

class ScienceFiction(Movie):
    pass

class History(Movie):
    pass

class Adventure(Movie):
    pass

# Run Doctests
run_doctests(verbose=True)