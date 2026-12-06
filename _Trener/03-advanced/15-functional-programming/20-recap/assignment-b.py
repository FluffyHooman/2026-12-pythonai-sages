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
>>> assert len(result) > 0
>>> assert all(type(x) is dict for x in result)

>>> pprint(result, width=200, sort_dicts=False)
[{'firstname': 'Alice', 'lastname': 'Apricot', 'addresses': '2101 E NASA Pkwy,Houston,77058,Texas,USA'},
 {'firstname': 'Bob', 'lastname': 'Blackthorn', 'addresses': '1094 VAB Rd,Cape Canaveral,32899,Florida,USA'},
 {'firstname': 'Carol', 'lastname': 'Corn', 'addresses': '4800 Oak Grove Dr,Pasadena,91109,California,USA;2825 E Ave P,Palmdale,93550,California,USA'},
 {'firstname': 'Dave', 'lastname': 'Durian', 'addresses': 'Linder Hoehe,Cologne,51147,North Rhine-Westphalia,Germany'},
 {'firstname': 'Eve', 'lastname': 'Elderberry', 'addresses': ',Космодро́м Байкону́р,,Кызылординская область,Қазақстан;,Звёздный городо́к,141160,Московская область,Россия'},
 {'firstname': 'Mallory', 'lastname': 'Melon', 'addresses': ''}]
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
result: map

# endregion

# Treść zadania
# 1. Zapisz dane relacyjne do formatu CSV
# 2. Przekonwertuj `DATA` do `result: list[dict[str,str]]`
# 3. Wymagania niefunkcjonalne:
#    - Użyj `,` do oddzielenia pól
#    - Użyj `;` do oddzielenia instancji
# 4. Kontakt ma zero lub wiele adresów
# 5. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `map()`
# - `dict()`
# - `dict.values()`
# - `dict.get()`
# - `str.join()`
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

# Oczekiwany wynik
# >>> result
# [{'firstname': 'Alice', 'lastname': 'Apricot', 'addresses': '2101 E NASA Pkwy,Houston,77058,Texas,USA'},
#  {'firstname': 'Bob', 'lastname': 'Blackthorn', 'addresses': '1094 VAB Rd,Cape Canaveral,32899,Florida,USA'},
#  {'firstname': 'Carol', 'lastname': 'Corn', 'addresses': '4800 Oak Grove Dr,Pasadena,91109,California,USA;2825 E Ave P,Palmdale,93550,California,USA'},
#  {'firstname': 'Dave', 'lastname': 'Durian', 'addresses': 'Linder Hoehe,Cologne,51147,North Rhine-Westphalia,Germany'},
#  {'firstname': 'Eve', 'lastname': 'Elderberry', 'addresses': ',Космодро́м Байкону́р,,Кызылординская область,Қазақстан;,Звёздный городо́к,141160,Московская область,Россия'},
#  {'firstname': 'Mallory', 'lastname': 'Melon', 'addresses': ''}]

# Twoje rozwiązanie
result = ...

# Run Doctests
run_doctests(verbose=True)