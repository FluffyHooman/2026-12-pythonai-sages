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

# Referencje
# [1]: https://petstore.swagger.io/#/pet/getPetById

# Doctests
"""
>>> import sys; sys.tracebacklimit = 0

>>> assert sys.version_info >= (3, 9), \
'Python has an is invalid version; expected: `3.9` or newer.'

>>> from inspect import isclass
>>> from dataclasses import is_dataclass
>>> import json

>>> assert isclass(Pet), \
'Object `Pet` has an invalid type; expected: `class`.'

>>> assert is_dataclass(Pet)

>>> fields = {'id', 'category', 'name', 'photoUrls', 'tags', 'status'}
>>> assert set(Pet.__dataclass_fields__.keys()) == fields, \
f'Invalid fields, your fields should be: {fields}'

>>> from typing import get_type_hints
>>> annotations = get_type_hints(Pet)
>>>
>>> assert annotations['id'] == int
>>> assert annotations['category'] == str
>>> assert annotations['name'] == str
>>> assert annotations['photoUrls'] == str
>>> assert annotations['tags'] == list[str]
>>> assert annotations['status'] == str

>>> from hashlib import sha1
>>> hex = sha1(DATA.encode()).hexdigest()
>>> assert hex == '678056047aaf56a0435073d4ca43cc493bc9288e' , \
'Variable `DATA` was modified; do not modify it.'

>>> data = json.loads(DATA)
>>> result = Pet(**data)

>>> result  # doctest: +NORMALIZE_WHITESPACE
Pet(id=0, category='dogs', name='doggie', photoUrls='img/dogs/0.png',
    tags=['dog', 'hot-dog'], status='available')
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
Pet: type
id: int
category: str
name: str
photoUrls: str
tags: list[str]
status: str

# endregion

# Importy
from dataclasses import dataclass

# Treść zadania
# 1. Zmienna `DATA` zawiera dane w formacie JSON otrzymane z API systemu [1]
# 2. Wykorzystując `dataclass` zamodeluj dane aby stworzyć klasę `Pet`
# 3. Nie wykonuj konwersji `DATA` do obiektów klas (tylko zamodeluj klasy)
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = """
{
  "id": 0,
  "category": "dogs",
  "name": "doggie",
  "photoUrls": "img/dogs/0.png",
  "tags": ["dog", "hot-dog"],
  "status": "available"
}
"""

# Oczekiwany wynik
# >>> data = json.loads(DATA)
# >>> result = Pet(**data)
#
# >>> result
# Pet(id=0, category='dogs', name='doggie', photoUrls='img/dogs/0.png',
#     tags=['dog', 'hot-dog'], status='available')

# Twoje rozwiązanie
@dataclass
class Pet:
    ...

# Run Doctests
run_doctests(verbose=True)