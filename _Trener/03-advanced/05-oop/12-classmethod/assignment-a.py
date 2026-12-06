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

>>> assert isclass(Book), \
'Object `Book` has an invalid type; expected: `class`.'

>>> assert isclass(ScienceFiction), \
'Object `ScienceFiction` has an invalid type; expected: `class`.'

>>> assert isclass(History), \
'Object `History` has an invalid type; expected: `class`.'

>>> assert isclass(Adventure), \
'Object `Adventure` has an invalid type; expected: `class`.'

>>> MARTIAN = ('Martian', 'Andy Weir')
>>> martian = ScienceFiction.from_tuple(MARTIAN)
>>> assert type(martian.title) is str
>>> assert type(martian.author) is str
>>> assert martian.title == 'Martian'
>>> assert martian.author == 'Andy Weir'

>>> DUNE = ('Dune', 'Frank Herbert')
>>> dune = Adventure.from_tuple(DUNE)
>>> assert type(dune.title) is str
>>> assert type(dune.author) is str
>>> assert dune.title == 'Dune'
>>> assert dune.author == 'Frank Herbert'

>>> RIGHT_STUFF = ('The Right Stuff', 'Tom Wolfe')
>>> right_stuff = History.from_tuple(RIGHT_STUFF)
>>> assert type(right_stuff.title) is str
>>> assert type(right_stuff.author) is str
>>> assert right_stuff.title == 'The Right Stuff'
>>> assert right_stuff.author == 'Tom Wolfe'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
Book: type
from_tuple: Callable[[type, tuple[str,str]], object]

# endregion

# Treść zadania
# 1. Zmodyfikuj klasę `Book`
# 2. Zdefiniuj classmethod `from_tuple()`:
#    - parametr `data: tuple[str,str]`, przykład: ('Martian', 'Andy Weir')
#    - zwraca instancję klasy na której została wykonana
# 3. Uruchom doctesty - wszystkie muszą się powieść

# Oczekiwany wynik
# >>> data = ('Martian', 'Andy Weir')
# >>> result = ScienceFiction.from_tuple(data)
# >>>
# >>> result.title
# 'Martian'
# >>> result.author
# 'Andy Weir'

# Twoje rozwiązanie
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    @classmethod
    def from_tuple(cls, data: tuple[str,str]):
        ...

class ScienceFiction(Book):
    pass

class History(Book):
    pass

class Adventure(Book):
    pass

# Run Doctests
run_doctests(verbose=True)