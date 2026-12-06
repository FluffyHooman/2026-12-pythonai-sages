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
>>> from inspect import isclass
>>> from dataclasses import is_dataclass

>>> assert isclass(Astronaut), \
'Object `Astronaut` has an invalid type; expected: `class`.'

>>> assert isclass(Address), \
'Object `Address` has an invalid type; expected: `class`.'

>>> assert is_dataclass(Astronaut)
>>> assert is_dataclass(Address)

>>> astronaut = Astronaut.__dataclass_fields__
>>> address = Address.__dataclass_fields__

>>> assert 'firstname' in astronaut, \
'Class Astronaut is missing field: firstname'

>>> assert 'lastname' in astronaut, \
'Class Astronaut is missing field: lastname'

>>> assert 'addresses' in astronaut, \
'Class Astronaut is missing field: addresses'

>>> assert 'street' in address, \
'Class Address is missing field: street'

>>> assert 'city' in address, \
'Class Address is missing field: city'

>>> assert 'postcode' in address, \
'Class Address is missing field: postcode'

>>> assert 'region' in address, \
'Class Address is missing field: region'

>>> assert 'country' in address, \
'Class Address is missing field: country'

>>> assert astronaut['firstname'].type is str, \
'Astronaut.firstname has invalid type annotation, expected: str'

>>> assert astronaut['lastname'].type is str, \
'Astronaut.lastname has invalid type annotation, expected: str'

>>> assert astronaut['addresses'].type.__name__ == 'list', \
'Astronaut.addresses has invalid type annotation, expected: list[Address]'

>>> assert address['street'].type is Optional[str], \
'Address.street has invalid type annotation, expected: Optional[str]'

>>> assert address['city'].type is str, \
'Address.city has invalid type annotation, expected: str'

>>> assert address['postcode'].type is Optional[int], \
'Address.postcode has invalid type annotation, expected: Optional[int]'

>>> assert address['region'].type is str, \
'Address.region has invalid type annotation, expected: str'

>>> assert address['country'].type is str, \
'Address.country has invalid type annotation, expected: str'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
Address: type
Astronaut: type

# endregion

# Importy
from typing import Optional
from dataclasses import dataclass, field

# Treść zadania
# 1. Zamodeluj `DATA` wykorzystując `dataclass`
# 2. Stwórz definicję klas, pól i ich typów
#    - Nie używaj składni Optional z Python 3.10, np.: `str | None`
#    - Użyj starego sposobu, tj. `Optional[str]`
# 3. Wymagania niefunkcjonalne:
#    - Użyj SQLAlchemy ORM do stworzenia modeli
#    - Nie konwertuj danych, tylko je zamodeluj
#    - Możesz użyć dowolnego modułu z biblioteki standardowej
#    - Możesz użyć SQLAlchemy i Alembic
#    - Nie instaluj ani nie używaj dodatkowych pakietów
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Dane wejściowe
DATA = [
    {"firstname": "Alice", "lastname": "Apricot", "addresses": [
        {"street": "2101 E NASA Pkwy", "city": "Houston", "postcode": "77058", "region": "Texas", "country": "USA"}
    ]},

    {"firstname": "Bob", "lastname": "Blackthorn", "addresses": [
        {"street": "1094 VAB Rd", "city": "Cape Canaveral", "postcode": "32899", "region": "Florida", "country": "USA"}
    ]},

    {"firstname": "Carol", "lastname": "Corn", "addresses": [
        {"street": "4800 Oak Grove Dr", "city": "Pasadena", "postcode": "91109", "region": "California", "country": "USA"},
        {"street": "2825 E Ave P", "city": "Palmdale", "postcode": "93550", "region": "California", "country": "USA"}
    ]},

    {"firstname": "Dave", "lastname": "Durian", "addresses": [
        {"street": "Linder Hoehe", "city": "Cologne", "postcode": "51147", "region": "North Rhine-Westphalia", "country": "Germany"}
    ]},

    {"firstname": "Eve", "lastname": "Elderberry", "addresses": [
        {"street": "", "city": "Космодро́м Байкону́р", "postcode": "", "region": "Кызылординская область", "country": "Қазақстан"},
        {"street": "", "city": "Звёздный городо́к", "postcode": "141160", "region": "Московская область", "country": "Россия"}
    ]},

    {"firstname": "Mallory", "lastname": "Melon", "addresses": []}
]

# Twoje rozwiązanie
class Address:
    ...

class Astronaut:
    ...

# Run Doctests
run_doctests(verbose=True)