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
>>> from dataclasses import is_dataclass
>>> from typing import get_type_hints

>>> assert isclass(User), \
'Object `User` has an invalid type; expected: `class`.'

>>> assert isclass(Address), \
'Object `Address` has an invalid type; expected: `class`.'

>>> assert is_dataclass(User)
>>> assert is_dataclass(Address)

>>> user = get_type_hints(User)
>>> address = get_type_hints(Address)

>>> assert 'firstname' in user, \
'Class User is missing field: firstname'

>>> assert 'lastname' in user, \
'Class User is missing field: lastname'

>>> assert 'addresses' in user, \
'Class User is missing field: addresses'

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

>>> assert user['firstname'] is str, \
'User.firstname has invalid type annotation, expected: str'

>>> assert user['lastname'] is str, \
'User.lastname has invalid type annotation, expected: str'

>>> assert user['addresses'] == list[Address], \
'User.addresses has invalid type annotation, expected: list[Address]'

>>> assert address['street'] == str, \
'Address.street has invalid type annotation, expected: str'

>>> assert address['city'] is str, \
'Address.city has invalid type annotation, expected: str'

>>> assert address['postcode'] is str, \
'Address.postcode has invalid type annotation, expected: str'

>>> assert address['region'] is str, \
'Address.region has invalid type annotation, expected: str'

>>> assert address['country'] is str, \
'Address.country has invalid type annotation, expected: str'
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
Address: type
User: type

# endregion

# Importy
from dataclasses import dataclass

# Treść zadania
# 1. Zamodeluj `DATA` wykorzystując `dataclass`
# 2. Stwórz definicję klas, pól i ich typów
# 3. Nie wykonuj konwersji `DATA` do obiektów klas (tylko zamodeluj klasy)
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

# Oczekiwany wynik
# @dataclass
# class Address:
#     street: str
#     city: str
#     ...
#
# @dataclass
# class User:
#     firstname: str
#     lastname: str
#     ...

# Twoje rozwiązanie
@dataclass
class Address:
    ...

@dataclass
class User:
    ...

# Run Doctests
run_doctests(verbose=True)