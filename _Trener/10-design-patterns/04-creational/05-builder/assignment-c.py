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

>>> result = Email()
>>> vars(result)
{'recipient': None, 'sender': None, 'subject': None, 'body': None}

>>> result = Email()
>>> result.with_recipient('mallory@example.net')
Traceback (most recent call last):
ValueError: Invalid recipient

>>> result = Email()
>>> result.with_sender('mallory@example.net')
Traceback (most recent call last):
ValueError: Invalid sender

>>> result = (
...     Email()
...     .with_recipient('alice@example.com')
...     .with_sender('bob@example.com')
...     .with_subject('Hello from Mars')
...     .with_body('Greetings from Red Planet')
... )

>>> from pprint import pprint
>>> pprint(vars(result), width=72, sort_dicts=False)
{'recipient': 'alice@example.com',
 'sender': 'bob@example.com',
 'subject': b'Hello from Mars',
 'body': b'Greetings from Red Planet'}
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

# Importy
import re

# Treść zadania
# 1. Stwórz klasę `Email`
# 2. Użyj wzorca builder, aby ustawić:
#    - `recipient: str` zweryfikuj adres e-mail za pomocą wyrażenia regularnego
#    - `sender: str` zweryfikuj adres e-mail za pomocą wyrażenia regularnego
# 3. Do walidacji email użyj wzorca regex: `r'^[a-z]+@example.com$'`
# 4. Jeżeli adres e-mail nie jest poprawny, zgłoś wyjątek `ValueError`
#    z komunikatem: `Invalid recipient` lub `Invalid sender`
# 4. Uruchom doctesty - wszystkie muszą się powieść

# region <kliknij tutaj aby pokazać podpowiedzi>
# - `re.match()`
# endregion

# Twoje rozwiązanie
class Email:
    recipient: str
    sender: str
    subject: bytes
    body: bytes

    def __init__(self):
        self.recipient = None
        self.sender = None
        self.subject = None
        self.body = None

    def with_recipient(self, recipient):
        self.recipient = recipient
        return self

    def with_sender(self, sender):
        self.sender = sender
        return self

    def with_subject(self, subject):
        self.subject = subject.encode('utf-8')
        return self

    def with_body(self, body):
        self.body = body.encode('utf-8')
        return self

# Run Doctests
run_doctests(verbose=True)