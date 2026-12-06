from os import getenv

DEBUG = bool(getenv('DEBUG', default=False))