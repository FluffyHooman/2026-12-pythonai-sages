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

>>> from pprint import pprint

>>> result = list(result)
>>> assert type(result) is list
>>> assert all(type(user) is User for user in result)

>>> assert all(type(addr) is Address
...            for user in result
...            for addr in user.addresses)

>>> pprint(result, width=300)
[User(firstname='Alice', lastname='Apricot', addresses=(Address(street='2101 E NASA Pkwy', city='Houston', postcode='77058', region='Texas', country='USA'),)),
 User(firstname='Bob', lastname='Blackthorn', addresses=(Address(street='1094 VAB Rd', city='Cape Canaveral', postcode='32899', region='Florida', country='USA'),)),
 User(firstname='Carol', lastname='Corn', addresses=(Address(street='4800 Oak Grove Dr', city='Pasadena', postcode='91109', region='California', country='USA'), Address(street='2825 E Ave P', city='Palmdale', postcode='93550', region='California', country='USA'))),
 User(firstname='Dave', lastname='Durian', addresses=(Address(street='Linder Hoehe', city='Cologne', postcode='51147', region='North Rhine-Westphalia', country='Germany'),)),
 User(firstname='Eve', lastname='Elderberry', addresses=(Address(street='', city='Космодро́м Байкону́р', postcode='', region='Кызылординская область', country='Қазақстан'), Address(street='', city='Звёздный городо́к', postcode='141160', region='Московская область', country='Россия'))),
 User(firstname='Mallory', lastname='Melon', addresses=())]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: map

# endregion

# Importy
from dataclasses import dataclass
from itertools import starmap

# Treść zadania
# 1. W `DATA` mamy dwie klasy
# 2. Zamodeluj problem wykorzystując klasy i relacje między nimi
# 3. Twórz instancje dynamicznie na podstawie `DATA`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `dict.get()`
# - `dict.values()`
# - `map()`
# - `starmap()`
# - `tuple()`
# endregion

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

@dataclass
class Address:
    street: str
    city: str
    postcode: str
    region: str
    country: str

@dataclass
class User:
    firstname: str
    lastname: str
    addresses: tuple[Address, ...]

# Oczekiwany wynik
# >>> result
# [User(firstname='Alice', lastname='Apricot', addresses=(Address(street='2101 E NASA Pkwy', city='Houston', postcode='77058', region='Texas', country='USA'),)),
#  User(firstname='Bob', lastname='Blackthorn', addresses=(Address(street='1094 VAB Rd', city='Cape Canaveral', postcode='32899', region='Florida', country='USA'),)),
#  User(firstname='Carol', lastname='Corn', addresses=(Address(street='4800 Oak Grove Dr', city='Pasadena', postcode='91109', region='California', country='USA'), Address(street='2825 E Ave P', city='Palmdale', postcode='93550', region='California', country='USA'))),
#  User(firstname='Dave', lastname='Durian', addresses=(Address(street='Linder Hoehe', city='Cologne', postcode='51147', region='North Rhine-Westphalia', country='Germany'),)),
#  User(firstname='Eve', lastname='Elderberry', addresses=(Address(street='', city='Космодро́м Байкону́р', postcode='', region='Кызылординская область', country='Қазақстан'), Address(street='', city='Звёздный городо́к', postcode='141160', region='Московская область', country='Россия'))),
#  User(firstname='Mallory', lastname='Melon', addresses=())]

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)