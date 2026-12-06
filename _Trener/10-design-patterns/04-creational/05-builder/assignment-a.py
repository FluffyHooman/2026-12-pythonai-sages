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

>>> result = Email()
>>> vars(result)
{'recipient': None, 'sender': None, 'subject': None, 'body': None}

>>> result = (
...     Email()
...     .with_recipient('mwatney@nasa.gov')
...     .with_sender('mlewis@nasa.gov')
...     .with_subject('Hello from Mars')
...     .with_body('Greetings from Red Planet')
... )

>>> pprint(vars(result), width=72, sort_dicts=False)
{'recipient': 'mwatney@nasa.gov',
 'sender': 'mlewis@nasa.gov',
 'subject': 'Hello from Mars',
 'body': 'Greetings from Red Planet'}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
Email: type
with_recipient: Callable[[object, str], object]
with_sender: Callable[[object, str], object]
with_subject: Callable[[object, str], object]
with_body: Callable[[object, str], object]

# endregion

# Treść zadania
# 1. Stwórz klasę `Email`
# 2. Użyj wzorca builder, aby ustawić:
#    - `recipient: str`
#    - `sender: str`
#    - `subject: str`
#    - `body: str`
# 3. Pamiętaj o metodzie `__init__` inicjującej wszystkie wartości na `None`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# Twoje rozwiązanie
class Email:
    recipient: str
    sender: str
    subject: str
    body: str

# Run Doctests
run_doctests(verbose=True)