""" # doctest: +SKIP_FILE
>>> import sys; sys.tracebacklimit = 0

>>> assert get_python() >= (3, 13, 0), \
'Python 3.13+ is required'

>>> assert get_venv(), \
'Using `venv` virtual environment is recommended.'

>>> assert not missing_modules(), \
'You need to install all modules from `requirements.txt` file.'
"""
from importlib import metadata
from pprint import pformat
import os
import re
import sys


def get_requirements():
    module_name = re.compile(r'(^[\w_\-]+).*')
    with open('requirements.txt') as file:
        return sorted(module_name.findall(line)[0].lower() for line in file
                      if line.strip() and not line.startswith('#'))

def get_modules():
    installed = metadata.distributions()
    return sorted((pkg.name.lower(), pkg.version) for pkg in installed)

def missing_modules():
    requirements = set(get_requirements())
    installed = set(name for name,version in get_modules())
    return (requirements - installed) or None

def get_python():
    return sys.version_info[:3]

def get_venv():
    return (
        hasattr(sys, "real_prefix")
        or sys.prefix != sys.base_prefix
        or "VIRTUAL_ENV" in os.environ
    )

def get_executable():
    return sys.executable


print(f'Python: {get_python()}')
print(f'Executable: {get_executable()}')
print(f'Venv: {get_venv()}')
print()
print(f'Required Packages:\n{pformat(get_requirements(), width=40)}')
print()
print(f'Installed Packages:\n{pformat(get_modules(), width=40)}')
print()
print(f'Missing Packages:\n{pformat(missing_modules(), width=20)}')
