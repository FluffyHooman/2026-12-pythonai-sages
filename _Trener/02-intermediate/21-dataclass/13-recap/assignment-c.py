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
>>> from inspect import isclass
>>> from dataclasses import is_dataclass
>>> import json

>>> assert isclass(Pet), \
'Object `Pet` has an invalid type; expected: `class`.'

>>> assert isclass(Category), \
'Object `Category` has an invalid type; expected: `class`.'

>>> assert isclass(Tag), \
'Object `Tag` has an invalid type; expected: `class`.'

>>> assert is_dataclass(Pet)
>>> assert is_dataclass(Category)
>>> assert is_dataclass(Tag)

>>> fields = {'id', 'category', 'name', 'photoUrls', 'tags', 'status'}
>>> assert set(Pet.__dataclass_fields__.keys()) == fields, \
f'Invalid fields, your fields should be: {fields}'

>>> data = json.loads(DATA)
>>> result = Pet(**data)
>>> result.category = Category(**result.category)
>>> result.tags = [Tag(**tag) for tag in result.tags]

>>> result  # doctest: +NORMALIZE_WHITESPACE
Pet(id=0, category=Category(id=0, name='dogs'), name='doggie',
    photoUrls=['img/dogs/0.png'], tags=[Tag(id=0, name='dog'),
                                        Tag(id=1, name='hot-dog')],
    status='available')
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
Category: type
Tag: type
Pet: type

# endregion

# Importy
from dataclasses import dataclass

# Treść zadania
# 1. Zmienna `DATA` zawiera dane w formacie JSON otrzymane z API systemu [1]
# 2. Wykorzystując `dataclass` zamodeluj:
#    - Stwórz klasę `Pet`
#    - Stwórz klasę `Category`
#    - Stwórz klasę `Tags`
# 3. Zamodeluj relacje między klasami
# 4. Nie wykonuj konwersji `DATA` do obiektów klas (tylko zamodeluj klasy)
# 5. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = """
{
  "id": 0,
  "category": {
    "id": 0,
    "name": "dogs"
  },
  "name": "doggie",
  "photoUrls": [
    "img/dogs/0.png"
  ],
  "tags": [
    {
      "id": 0,
      "name": "dog"
    },
    {
      "id": 1,
      "name": "hot-dog"
    }
  ],
  "status": "available"
}
"""

@dataclass
class Category:
    id: int
    name: str

@dataclass
class Tag:
    id: int
    name: str

# Oczekiwany wynik
# @dataclass
# class Pet:
#     id: int
#     category: Category
#     ...

# Twoje rozwiązanie
@dataclass
class Pet:
    id: ...
    category: ...
    name: ...
    photoUrls: ...
    tags: ...
    status: ...

# Run Doctests
run_doctests(verbose=True)