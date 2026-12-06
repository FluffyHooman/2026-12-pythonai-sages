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
{'recipient': None, 'sender': None, 'subject': None, 'body': None, 'attachment': None}

>>> result = (
...     Email()
...     .with_recipient('mwatney@example.com')
...     .with_sender('mlewis@example.com')
...     .with_subject('Hello from Mars')
...     .with_body('Greetings from Red Planet')
...     .with_attachment(b'myfile.txt')
... )

>>> pprint(vars(result), width=72, sort_dicts=False)
{'recipient': 'mwatney@example.com',
 'sender': 'mlewis@example.com',
 'subject': b'Hello from Mars',
 'body': b'Greetings from Red Planet',
 'attachment': b'bXlmaWxlLnR4dA=='}
"""
from doctest import testmod as run_doctests

# Oczekiwane typy
from typing import Callable
Email: type
with_recipient: Callable[[object, str], object]
with_sender: Callable[[object, str], object]
with_subject: Callable[[object, str], object]
with_body: Callable[[object, str], object]
with_attachment: Callable[[object, bytes], object]

# endregion

# Importy
import re
from base64 import b64encode

# Treść zadania
# 1. Stwórz klasę `Email`
# 2. Użyj wzorca builder, aby ustawić:
#    - `attachment: bytes` zakodowane w standardzie base64
# 3. Pamiętaj o metodzie `__init__` inicjującej wszystkie wartości
# 4. Uruchom doctesty - wszystkie muszą się powieść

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

    def with_recipient(self, recipient, pattern=r'^[a-z]+@example.com$'):
        if not re.match(pattern, recipient):
            raise ValueError('Invalid recipient')
        self.recipient = recipient
        return self

    def with_sender(self, sender, pattern=r'^[a-z]+@example.com$'):
        if not re.match(pattern, sender):
            raise ValueError('Invalid sender')
        self.sender = sender
        return self

    def with_subject(self, subject):
        self.subject = subject.encode('utf-8')
        return self

    def with_body(self, body):
        self.body = body.encode('utf-8')
        return self

    def with_attachment(self, attachment):
        ...

# Run Doctests
run_doctests(verbose=True)