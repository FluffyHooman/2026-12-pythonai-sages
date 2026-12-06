# %% About
# - Name: File Read Passwd
# - Difficulty: hard
# - Lines: 77
# - Minutes: 89

# %% License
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

# %% English
# 0. Commit and push your current state of repository
# 1. In the current directory, the following files were saved:
#    - `FILE_PASSWD` with content of `etc-passwd.txt` file
#    - `FILE_SHADOW` with content of `etc-shadow.txt` file
#    - `FILE_GROUP` with content of `etc-group`.txt file
# 2. Define variable `result: list[dict]` with user data,
#    whose `UID` is greater or equal to 1000, dict keys are:
#    - groups_names: list[str]
#    - passwd_comment: str | None
#    - passwd_gid: int | None
#    - passwd_home: str | None
#    - passwd_login: str | None
#    - passwd_password: str | None
#    - passwd_shell: str | None
#    - passwd_uid: int | None
#    - shadow_algorithm: str | None
#    - shadow_expiration: date | None
#    - shadow_hash: str | None
#    - shadow_inactive: int | None
#    - shadow_last_change: date | None
#    - shadow_locked: bool
#    - shadow_max_age: int | None
#    - shadow_min_age: int | None
#    - shadow_password: str | None
#    - shadow_reserved: str | None
#    - shadow_salt: str | None
#    - shadow_warning: int | None
# 3. Run doctests - all must succeed

# %% Polish
# 0. Zakomituj i pusznij (commit i push) obecny stan repozytorium
# 1. W obecnym katalogu zapisano następujące pliki:
#    - `FILE_PASSWD` z zawartością pliku `etc-passwd.txt`
#    - `FILE_SHADOW` z zawartością pliku `etc-shadow.txt`
#    - `FILE_GROUP` z zawartością pliku `etc-group.txt`
# 2. Zdefiniuj zmienną `result: list[dict]` z danymi użytkowników,
#    których `UID` jest większy lub równy niż 1000, klucze to:
#    - groups_names: list[str]
#    - passwd_comment: str | None
#    - passwd_gid: int | None
#    - passwd_home: str | None
#    - passwd_login: str | None
#    - passwd_password: str | None
#    - passwd_shell: str | None
#    - passwd_uid: int | None
#    - shadow_algorithm: str | None
#    - shadow_expiration: date | None
#    - shadow_hash: str | None
#    - shadow_inactive: int | None
#    - shadow_last_change: date | None
#    - shadow_locked: bool
#    - shadow_max_age: int | None
#    - shadow_min_age: int | None
#    - shadow_password: str | None
#    - shadow_reserved: str | None
#    - shadow_salt: str | None
#    - shadow_warning: int | None
# 3. Uruchom doctesty - wszystkie muszą się powieść

# %% References
# [1] passwd(5) - File Formats Manual
#     Year: 2017
#     Retrieved: 2025-02-14
#     URL: https://manpages.debian.org/unstable/passwd/passwd.5.en.html
#
# [2] shadow(5) - File Formats Manual
#     Year: 2017
#     Retrieved: 2025-02-14
#     URL: https://manpages.debian.org/unstable/passwd/shadow.5.en.html
#
# [3] crypt(5) - File Formats Manual
#     Year: 2017
#     Retrieved: 2025-02-14
#     URL: https://manpages.debian.org/unstable/libcrypt-dev/crypt.5.en.html

# %% Expected
# [{'groups_names': ['users', 'staff'],
#   'passwd_comment': 'Alice',
#   'passwd_gid': 1000,
#   'passwd_home': '/home/alice',
#   'passwd_login': 'alice',
#   'passwd_password': 'x',
#   'passwd_shell': '/bin/bash',
#   'passwd_uid': 1000,
#   'shadow_algorithm': 'sha512crypt',
#   'shadow_expiration': None,
#   'shadow_hash': 'bXGOh7dIfOWpUb/Tuqr7yQVCqL3UkrJns9.7msfvMg4ZO/PsFC5Tbt32PXAw9qRFEBs1254aLimFeNM8YsYOv.',
#   'shadow_inactive': None,
#   'shadow_last_change': datetime.date(2015, 4, 25),
#   'shadow_locked': False,
#   'shadow_max_age': None,
#   'shadow_min_age': None,
#   'shadow_password': '$6$5H0QpwprRiJQR19Y$bXGOh7dIfOWpUb/Tuqr7yQVCqL3UkrJns9.7msfvMg4ZO/PsFC5Tbt32PXAw9qRFEBs1254aLimFeNM8YsYOv.',
#   'shadow_reserved': None,
#   'shadow_salt': '5H0QpwprRiJQR19Y',
#   'shadow_warning': None}, ...]

# %% Example

# Structure of `/etc/passwd` file [1]:
#
# | Field    | Type | Description                       |
# |----------|------|-----------------------------------|
# | login    | str  | login name                        |
# | password | str  | optional encrypted password       |
# | uid      | int  | numerical user ID                 |
# | gid      | int  | numerical group ID                |
# | comment  | str  | user name or comment field        |
# | home     | str  | user home directory               |
# | shell    | str  | optional user command interpreter |
#
# If the password field is a lower-case 'x', then the encrypted
# password is actually stored in the `/etc/shadow` file instead
#
# Example:
# - alice:x:1000:1000:Alice:/home/alice:/bin/bash
# - [login]:[password]:[uid]:[gid]:[comment]:[home]:[shell]

# Structure of `/etc/shadow` file [2]:
#
# | Field       | Type         | Description                                                     |
# |-------------|--------------|-----------------------------------------------------------------|
# | login       | str          | login name, matching `/etc/passwd`                              |
# | password    | str          | encrypted password (see below for more details)                 |
# | last_change | date or None | days since 1970-01-01 when the password was changed             |
# | min_age     | int or None  | days before which password may not be changed                   |
# | max_age     | int or None  | days after which password must be changed                       |
# | warning     | int or None  | days before `max_age` to warn the user to change their password |
# | inactive    | int or None  | days after password expires that account is disabled            |
# | expiration  | date or None | days since 1970-01-01 when account will be disabled             |
# | reserved    | str or None  | this field is reserved for future use                           |
#
# Example:
# - alice:$6$wXtY9ZoG$MzaxvKfj3Z8F9G8wKz7LU0:18736:0:99999:7:::
# - [login]:[password]:[last_change]:[min_age]:[max_age]:[warning]:[inactive]:[expiration]:[reserved]
#
# Password field (split by `$`):
# - modifier
# - algorithm
# - salt
# - password hash
#
# Password algorithms [3]:
# - 1 - md5crypt
# - 2a - bcrypt (Blowfish)
# - 2b - bcrypt (Blowfish)
# - 2x - bcrypt (Blowfish)
# - 2y - bcrypt (Blowfish)
# - 3 - NTHASH
# - 5 - sha256crypt
# - 6 - sha512crypt
# - 7 - scrypt
# - y - yescrypt
# - 8 - PBKDF2 with different implementations
# - gy - gost-yescrypt
# - md5 - Solaris MD5
# - sha1 - PBKDF1 with SHA-1
# - none of the above - DES
#
# Password modifiers:
#
# | Modifier | Locked | Algorithm | Salt | Hash | Comment                                                   |
# |----------|--------|-----------|------|------|-----------------------------------------------------------|
# | ' '      | False  | None      | None | None | password not required to log in                           |
# | '*'      | True   | None      | None | None | password authentication disabled, can use `su` or SSH-key |
# | '!!'     | True   | None      | None | None | account inactivated by admin                              |
# | '!'      | True   | yes       | yes  | yes  | password authentication disabled, can use `su` or SSH-key |
# | ''       | False  | yes       | yes  | yes  | normal account                                            |
#
#
# Example 1:
# - $6$abcde$A1b2c3d4E5
# - [modifier]$[algorithm]$[salt]$[hash]
#
# - modifier: None
# - locked: False
# - algorithm: sha512crypt
# - salt: abcde
# - hash: A1b2c3d4E5
#
# Example 2:
# - !$1$abcde$A1b2c3d4E5
# - [modifier]$[algorithm]$[salt]$[hash]
#
# - modifier: !
# - locked: True
# - algorithm: md5crypt
# - salt: abcde
# - hash: A1b2c3d4E5
#
# Example 3:
# - *
# - [modifier]$[algorithm]$[salt]$[hash]
#
# - modifier: None
# - locked: True
# - algorithm: None
# - salt: None
# - hash: None

# Structure of `/etc/group` file:
#
# | Field    | Type | Description                                   |
# |----------|------|-----------------------------------------------|
# | name     | str  | group name                                    |
# | password | str  | 'x' indicates that shadow passwords are used  |
# | gid      | int  | group id                                      |
# | members  | list | comma-separated logins matching `/etc/passwd` |
#
# Example:
# - users::1001:alice,bob,carol,dave,eve
# - [name]:[password]:[gid]:[members]

# %% Hints
# - `len()`
# - `open().read()`
# - `str.splitlines()`
# - `str.strip()`
# - `str.startswith()`
# - `str.split()`
# - `str.isspace()`
# - `list.append()`
# - `datetime.date(1970, 1, 1)`
# - `datetime.timedelta(days=...)`
# - `dict.get()`
# - `dict.update()`
# - `dict1 | dict2`
# - `... if ... else ...`
# - `passwd['mwatney'] = {...}`
# - `shadow['mwatney'] = {...}`
# - `groups['mwatney'] = {...}`
# - `result['mwatney'] = dict1 | dict2 | dict3`

# %% Doctests
"""
>>> import sys; sys.tracebacklimit = 0

>>> assert sys.version_info >= (3, 9), \
'Python has an is invalid version; expected: `3.9` or newer.'

>>> from pprint import pprint
>>> pprint(result)
[{'groups_names': ['users', 'staff'],
  'passwd_comment': 'Alice',
  'passwd_gid': 1000,
  'passwd_home': '/home/alice',
  'passwd_login': 'alice',
  'passwd_password': 'x',
  'passwd_shell': '/bin/bash',
  'passwd_uid': 1000,
  'shadow_algorithm': 'sha512crypt',
  'shadow_expiration': None,
  'shadow_hash': 'bXGOh7dIfOWpUb/Tuqr7yQVCqL3UkrJns9.7msfvMg4ZO/PsFC5Tbt32PXAw9qRFEBs1254aLimFeNM8YsYOv.',
  'shadow_inactive': None,
  'shadow_last_change': datetime.date(2000, 1, 1),
  'shadow_locked': False,
  'shadow_max_age': 99999,
  'shadow_min_age': 0,
  'shadow_password': '$6$5H0QpwprRiJQR19Y$bXGOh7dIfOWpUb/Tuqr7yQVCqL3UkrJns9.7msfvMg4ZO/PsFC5Tbt32PXAw9qRFEBs1254aLimFeNM8YsYOv.',
  'shadow_reserved': None,
  'shadow_salt': '5H0QpwprRiJQR19Y',
  'shadow_warning': 7},
 {'groups_names': ['users', 'staff'],
  'passwd_comment': 'Bob',
  'passwd_gid': 1001,
  'passwd_home': '/home/bob',
  'passwd_login': 'bob',
  'passwd_password': 'x',
  'passwd_shell': '/bin/bash',
  'passwd_uid': 1001,
  'shadow_algorithm': 'sha512crypt',
  'shadow_expiration': None,
  'shadow_hash': 'tgfvvFWJJ5FKmoXiP5rXWOjwoEBOEoAuBi3EphRbJqqjWYvhEM2wa67L9XgQ7W591FxUNklkDIQsk4kijuhE50',
  'shadow_inactive': None,
  'shadow_last_change': datetime.date(2000, 1, 1),
  'shadow_locked': False,
  'shadow_max_age': 99999,
  'shadow_min_age': 0,
  'shadow_password': '$6$P9zn0KwR$tgfvvFWJJ5FKmoXiP5rXWOjwoEBOEoAuBi3EphRbJqqjWYvhEM2wa67L9XgQ7W591FxUNklkDIQsk4kijuhE50',
  'shadow_reserved': None,
  'shadow_salt': 'P9zn0KwR',
  'shadow_warning': 7},
 {'groups_names': ['users'],
  'passwd_comment': 'Carol',
  'passwd_gid': 1002,
  'passwd_home': '/home/carol',
  'passwd_login': 'carol',
  'passwd_password': 'x',
  'passwd_shell': '/bin/bash',
  'passwd_uid': 1002,
  'shadow_algorithm': 'md5crypt',
  'shadow_expiration': None,
  'shadow_hash': 'SWlkjRWexrXYgc98F.',
  'shadow_inactive': None,
  'shadow_last_change': datetime.date(2000, 1, 1),
  'shadow_locked': True,
  'shadow_max_age': 99999,
  'shadow_min_age': 0,
  'shadow_password': '!$1$.QKDPc5E$SWlkjRWexrXYgc98F.',
  'shadow_reserved': None,
  'shadow_salt': '.QKDPc5E',
  'shadow_warning': 7},
 {'groups_names': ['users'],
  'passwd_comment': 'Dave',
  'passwd_gid': 1003,
  'passwd_home': '/home/dave',
  'passwd_login': 'dave',
  'passwd_password': 'x',
  'passwd_shell': '/bin/bash',
  'passwd_uid': 1003,
  'shadow_algorithm': 'sha512crypt',
  'shadow_expiration': None,
  'shadow_hash': 'MxaKfj3Z8F9G8wKz7LU0',
  'shadow_inactive': None,
  'shadow_last_change': datetime.date(2000, 1, 1),
  'shadow_locked': True,
  'shadow_max_age': 99999,
  'shadow_min_age': 0,
  'shadow_password': '!$6$wXtY9ZoG$MxaKfj3Z8F9G8wKz7LU0',
  'shadow_reserved': None,
  'shadow_salt': 'wXtY9ZoG',
  'shadow_warning': 7},
 {'groups_names': ['users', 'staff', 'admins'],
  'passwd_comment': 'Eve',
  'passwd_gid': 1004,
  'passwd_home': '/home/eve',
  'passwd_login': 'eve',
  'passwd_password': 'x',
  'passwd_shell': '/bin/bash',
  'passwd_uid': 1004,
  'shadow_algorithm': None,
  'shadow_expiration': datetime.date(2000, 2, 1),
  'shadow_hash': None,
  'shadow_inactive': 30,
  'shadow_last_change': datetime.date(2000, 1, 1),
  'shadow_locked': True,
  'shadow_max_age': 90,
  'shadow_min_age': 0,
  'shadow_password': '!!',
  'shadow_reserved': None,
  'shadow_salt': None,
  'shadow_warning': 5},
 {'groups_names': [],
  'passwd_comment': 'Mallory',
  'passwd_gid': 1005,
  'passwd_home': '/home/mallory',
  'passwd_login': 'mallory',
  'passwd_password': 'x',
  'passwd_shell': '/bin/bash',
  'passwd_uid': 1005,
  'shadow_algorithm': None,
  'shadow_expiration': None,
  'shadow_hash': None,
  'shadow_inactive': None,
  'shadow_last_change': None,
  'shadow_locked': False,
  'shadow_max_age': None,
  'shadow_min_age': None,
  'shadow_password': ' ',
  'shadow_reserved': None,
  'shadow_salt': None,
  'shadow_warning': None}]

  >>> from os import remove
  >>> remove(FILE_GROUPS)
  >>> remove(FILE_SHADOW)
  >>> remove(FILE_PASSWD)
"""

# %% Run
# - PyCharm: right-click in the editor and `Run Doctest in ...`
# - PyCharm: keyboard shortcut `Control + Shift + F10`
# - Terminal: `python -m doctest -f -v myfile.py`

# %% Imports
from datetime import date, timedelta

# %% Types
result: list[dict[str, str|int|bool]]

# %% Data
FILE_PASSWD = 'etc_passwd.txt'
FILE_SHADOW = 'etc_shadow.txt'
FILE_GROUPS = 'etc_groups.txt'

ALGORITHMS = {
    '1': 'md5crypt',
    '2a': 'bcrypt (Blowfish)',
    '2b': 'bcrypt (Blowfish)',
    '2x': 'bcrypt (Blowfish)',
    '2y': 'bcrypt (Blowfish)',
    '3': 'NTHASH',
    '5': 'sha256crypt',
    '6': 'sha512crypt',
    '7': 'scrypt',
    'y': 'yescrypt',
    '8': 'PBKDF2',
    'gy': 'gost-yescrypt',
    'md5': 'Solaris MD5',
    'sha1': 'PBKDF1 with SHA-1',
    '': 'DES',
}


with open(FILE_PASSWD, mode='wt', encoding='utf-8') as file:
    file.write("""# File: /etc/passwd
root:x:0:0:root:/root:/bin/bash
daemon:x:1:1:daemon:/usr/sbin:/usr/sbin/nologin
bin:x:2:2:bin:/bin:/usr/sbin/nologin
sys:x:3:3:sys:/dev:/usr/sbin/nologin
alice:x:1000:1000:Alice:/home/alice:/bin/bash
bob:x:1001:1001:Bob:/home/bob:/bin/bash
carol:x:1002:1002:Carol:/home/carol:/bin/bash
dave:x:1003:1003:Dave:/home/dave:/bin/bash
eve:x:1004:1004:Eve:/home/eve:/bin/bash
mallory:x:1005:1005:Mallory:/home/mallory:/bin/bash
""")


with open(FILE_SHADOW, mode='wt', encoding='utf-8') as file:
    file.write("""# File: /etc/shadow
root:*:10957:0:99999:7:::
daemon:*:10957:0:99999:7:::
bin:*:10957:0:99999:7:::
sys:*:10957:0:99999:7:::
alice:$6$5H0QpwprRiJQR19Y$bXGOh7dIfOWpUb/Tuqr7yQVCqL3UkrJns9.7msfvMg4ZO/PsFC5Tbt32PXAw9qRFEBs1254aLimFeNM8YsYOv.:10957:0:99999:7:::
bob:$6$P9zn0KwR$tgfvvFWJJ5FKmoXiP5rXWOjwoEBOEoAuBi3EphRbJqqjWYvhEM2wa67L9XgQ7W591FxUNklkDIQsk4kijuhE50:10957:0:99999:7:::
carol:!$1$.QKDPc5E$SWlkjRWexrXYgc98F.:10957:0:99999:7:::
dave:!$6$wXtY9ZoG$MxaKfj3Z8F9G8wKz7LU0:10957:0:99999:7:::
eve:!!:10957:0:90:5:30:10988:
mallory: :::::::
""")


with open(FILE_GROUPS, mode='wt', encoding='utf-8') as file:
    file.write("""# File: /etc/group
root::0:root
daemon::1:root,daemon
bin::2:root,bin,daemon
sys::3:root
sudo::4:
users::1001:alice,bob,carol,dave,eve
staff::1002:alice,bob,eve
admins::1003:eve
""")

# %% Result
result = ...

# %% Solution
def asstr(string, default=None):
    """
    Convert string to str or return None
    1. If the string is not empty and not just whitespace, return it as is
    2. If the string is empty or only whitespace, return None

    >>> asstr('one')
    'one'
    >>> asstr('1')
    '1'
    >>> asstr(' ')
    ' '
    >>> asstr('') is None
    True
    """
    if string != '':
        return string
    else:
        return default


def asint(string, default=None):
    """
    Convert string to integer or return None
    1. If the string represents a valid integer, convert and return it
    2. If the string is empty or not a valid integer, return None

    >>> asint('1')
    1
    >>> asint('one') is None
    True
    >>> asint('') is None
    True
    """
    try:
        return int(string)
    except ValueError:
        return default


def asdate(string, since=date(1970,1,1), default=None):
    """
    Convert string to date since 1970-01-01 or return None
    1. If the string represents a valid integer, convert it to a date
    2. If the string is empty or not a valid integer, return None

    >>> asdate('0')
    datetime.date(1970, 1, 1)

    >>> asdate('1')
    datetime.date(1970, 1, 2)

    >>> asdate('31')
    datetime.date(1970, 2, 1)

    >>> asdate('365')
    datetime.date(1971, 1, 1)

    >>> asdate('10957')
    datetime.date(2000, 1, 1)

    >>> asdate('10988')
    datetime.date(2000, 2, 1)

    >>> asdate('one') is None
    True

    >>> asdate('') is None
    True
    """
    try:
        return since + timedelta(days=int(string))
    except ValueError:
        return default


def aslist(string, delimiter=',', default=[]):
    """
    Convert string to list or return empty list
    1. If the string is not empty, split it by the specified delimiter and return the list
    2. If the string is empty, return an empty list

    >>> aslist('alice,bob,carol')
    ['alice', 'bob', 'carol']

    >>> aslist('')
    []
    """
    if string != '':
        return string.split(delimiter)
    else:
        return default


def read(file, mode='rt', encoding='utf-8'):
    """
    Read file and return its content as a string
    1. Open file with given filename and encoding
    2. Read entire content of the file
    3. Return content as a string
    4. Close the file
    5. Handle potential file errors gracefully

    >>> from tempfile import NamedTemporaryFile
    >>>
    >>> with NamedTemporaryFile(mode='wt') as file:
    ...     _ = file.write('mystring\\n')
    ...     _ = file.seek(0)
    ...     result = read(file.name)
    >>>
    >>> result
    'mystring\\n'
    """
    with open(file, mode=mode, encoding=encoding) as file:
        return file.read()


def asrecords(string, delimiter=':', comment='#'):
    """
    Parse string into records
    1. Split string into lines
    2. Remove leading and trailing whitespace from each line
    3. Ignore empty lines and lines starting with comment character
    4. Split each line into fields using the specified delimiter
    5. Return a list of lists, each containing the fields of a record

    >>> DATA = '''alice:x:1000:1000:Alice:/home/alice:/bin/bash
    ... bob:x:1001:1001:Bob:/home/bob:/bin/bash
    ... carol:x:1002:1002:Carol:/home/carol:/bin/bash'''
    >>>
    >>> asrecords(DATA)  # doctest: +NORMALIZE_WHITESPACE
    [['alice', 'x', '1000', '1000', 'Alice', '/home/alice', '/bin/bash'],
     ['bob', 'x', '1001', '1001', 'Bob', '/home/bob', '/bin/bash'],
     ['carol', 'x', '1002', '1002', 'Carol', '/home/carol', '/bin/bash']]
    """
    return [x.split(delimiter)
            for x in string.splitlines()
            if not x.startswith(comment)
            and not x.isspace()]


def asmember(groups):
    """
    Parse group records into a dictionary
    1. For each record, extract fields and convert types as needed
    2. Store the fields in a dictionary with appropriate keys
    3. Return a dictionary mapping users to their group memberships

    >>> DATA = [
    ...     {'name': 'users', 'password': None, 'gid': 1001, 'members': ['alice', 'bob', 'carol', 'dave', 'eve']},
    ...     {'name': 'staff', 'password': None, 'gid': 1002, 'members': ['alice', 'bob', 'eve']},
    ...     {'name': 'admins', 'password': None, 'gid': 1003, 'members': ['eve']},
    ... ]
    >>>
    >>> asmember(DATA)  # doctest: +NORMALIZE_WHITESPACE
    {'alice': {'groups_names': ['users', 'staff']},
     'bob': {'groups_names': ['users', 'staff']},
     'carol': {'groups_names': ['users']},
     'dave': {'groups_names': ['users']},
     'eve': {'groups_names': ['users', 'staff', 'admins']}}
    """
    result = {}
    for group in groups:
        for member in group['members']:
            if member not in result:
                result[member] = {'groups_names': []}
            result[member]['groups_names'].append(group['name'])
    return result


def aslogins(records):
    """
    Get username from passwd records
    1. For each record, extract login
    2. Return a list of login names

    >>> DATA = [
    ...     ['alice', 'x', '1000', '1000', 'Alice', '/home/alice', '/bin/bash'],
    ...     ['bob', 'x', '1001', '1000', 'Bob', '/home/bob', '/bin/bash'],
    ...     ['carol', 'x', '1002', '1000', 'Carol', '/home/carol', '/bin/bash'],
    ... ]
    >>>
    >>> aslogins(DATA)
    ['alice', 'bob', 'carol']
    """
    return [login for login,*values in records]


def aspassword(string):
    """
    Parse password string into its components
    1. Determine if the password is locked based on its prefix
    2. Extract algorithm, salt, and hash from the password string
    3. Return a dictionary with the parsed components

    >>> aspassword(' ')
    {'shadow_locked': False, 'shadow_algorithm': None, 'shadow_salt': None, 'shadow_hash': None}

    >>> aspassword('*')
    {'shadow_locked': True, 'shadow_algorithm': None, 'shadow_salt': None, 'shadow_hash': None}

    >>> aspassword('!!')
    {'shadow_locked': True, 'shadow_algorithm': None, 'shadow_salt': None, 'shadow_hash': None}

    >>> aspassword('!$6$salt$hash')
    {'shadow_locked': True, 'shadow_algorithm': 'sha512crypt', 'shadow_salt': 'salt', 'shadow_hash': 'hash'}

    >>> aspassword('$6$salt$hash')
    {'shadow_locked': False, 'shadow_algorithm': 'sha512crypt', 'shadow_salt': 'salt', 'shadow_hash': 'hash'}
    """
    algorithm = None
    hash = None
    locked = None
    salt = None
    password = None
    match string.split('$'):
        case [' ']: locked = False
        case ['*']: locked = True
        case ['!!']: locked = True
        case ['!', algorithm, salt, hash]: locked = True
        case ['', algorithm, salt, hash]: locked = False
    return {
        'shadow_locked': locked,
        'shadow_algorithm': ALGORITHMS.get(algorithm),
        'shadow_salt': salt,
        'shadow_hash': hash,
    }


def aspasswd(records):
    """
    Parse passwd records into a dictionary
    1. For each record, extract fields and convert types as needed
    2. Store the fields in a dictionary with appropriate keys
    3. Return a dictionary mapping login names to their corresponding field dictionaries

    Structure of `/etc/passwd` file [1]:

    | Field    | Type | Description                       |
    |----------|------|-----------------------------------|
    | login    | str  | login name                        |
    | password | str  | optional encrypted password       |
    | uid      | int  | numerical user ID                 |
    | gid      | int  | numerical group ID                |
    | comment  | str  | user name or comment field        |
    | home     | str  | user home directory               |
    | shell    | str  | optional user command interpreter |

    If the password field is a lower-case 'x', then the encrypted
    password is actually stored in the `/etc/shadow` file instead

    Example:
    - alice:x:1000:1000:Alice:/home/alice:/bin/bash
    - [login]:[password]:[uid]:[gid]:[comment]:[home]:[shell]

    >>> DATA = [
    ...     ['alice', 'x', '1000', '1000', 'Alice', '/home/alice', '/bin/bash'],
    ...     ['bob', 'x', '1001', '1000', 'Bob', '/home/bob', '/bin/bash'],
    ...     ['carol', 'x', '1002', '1000', 'Carol', '/home/carol', '/bin/bash'],
    ... ]
    >>>
    >>> aspasswd(DATA)  # doctest: +NORMALIZE_WHITESPACE
    {'alice': {'passwd_login': 'alice',
               'passwd_password': 'x',
               'passwd_uid': 1000,
               'passwd_gid': 1000,
               'passwd_comment': 'Alice',
               'passwd_home': '/home/alice',
               'passwd_shell': '/bin/bash'},
     'bob': {'passwd_login': 'bob',
             'passwd_password': 'x',
             'passwd_uid': 1001,
             'passwd_gid': 1000,
             'passwd_comment': 'Bob',
             'passwd_home': '/home/bob',
             'passwd_shell': '/bin/bash'},
     'carol': {'passwd_login': 'carol',
               'passwd_password': 'x',
               'passwd_uid': 1002,
               'passwd_gid': 1000,
               'passwd_comment': 'Carol',
               'passwd_home': '/home/carol',
               'passwd_shell': '/bin/bash'}}
    """
    result = {}
    for login, *values in records:
         result[login] = {
            'passwd_login': asstr(login),
            'passwd_password': asstr(values[0]),
            'passwd_uid': asint(values[1]),
            'passwd_gid': asint(values[2]),
            'passwd_comment': asstr(values[3]),
            'passwd_home': asstr(values[4]),
            'passwd_shell': asstr(values[5]),
         }
    return result


def asgroups(records):
    """
    Parse group records into a dictionary
    1. For each record, extract fields and convert types as needed
    2. Store the fields in a dictionary with appropriate keys
    3. Return a dictionary mapping group names to their corresponding field dictionaries

    Structure of `/etc/group` file:

    | Field    | Type | Description                                   |
    |----------|------|-----------------------------------------------|
    | name     | str  | group name                                    |
    | password | str  | 'x' indicates that shadow passwords are used  |
    | gid      | int  | group id                                      |
    | members  | list | comma-separated logins matching `/etc/passwd` |

    Example:
    - users::1001:alice,bob,carol,dave,eve
    - [name]:[password]:[gid]:[members]

    >>> DATA = [
    ...     ['empty', '', '999', ''],
    ...     ['users', '', '1000', 'alice,bob,carol,dave,eve'],
    ...     ['staff', '', '1001', 'alice,bob,eve'],
    ...     ['admins', '', '1002', 'eve'],
    ... ]
    >>>
    >>> asgroups(DATA)  # doctest: +NORMALIZE_WHITESPACE
    [{'name': 'empty', 'password': None, 'gid': 999, 'members': []},
     {'name': 'users', 'password': None, 'gid': 1000, 'members': ['alice', 'bob', 'carol', 'dave', 'eve']},
     {'name': 'staff', 'password': None, 'gid': 1001, 'members': ['alice', 'bob', 'eve']},
     {'name': 'admins', 'password': None, 'gid': 1002, 'members': ['eve']}]
    """
    result = []
    for name, password, gid, members in records:
        result.append({
            'name': asstr(name),
            'password': asstr(password),
            'gid': asint(gid),
            'members': aslist(members),
        })
    return result


def asshadow(records):
    """
    Parse shadow records into a dictionary
    1. For each record, extract fields and convert types as needed
    2. Store the fields in a dictionary with appropriate keys
    3. Return a dictionary mapping login names to their corresponding field dictionaries

    Structure of `/etc/shadow` file [2]:

    | Field       | Type         | Description                                                     |
    |-------------|--------------|-----------------------------------------------------------------|
    | login       | str          | login name, matching `/etc/passwd`                              |
    | password    | str          | encrypted password (see below for more details)                 |
    | last_change | date or None | days since 1970-01-01 when the password was changed             |
    | min_age     | int or None  | days before which password may not be changed                   |
    | max_age     | int or None  | days after which password must be changed                       |
    | warning     | int or None  | days before `max_age` to warn the user to change their password |
    | inactive    | int or None  | days after password expires that account is disabled            |
    | expiration  | date or None | days since 1970-01-01 when account will be disabled             |
    | reserved    | str or None  | this field is reserved for future use                           |

    Example:
    - alice:$6$wXtY9ZoG$MzaxvKfj3Z8F9G8wKz7LU0:18736:0:99999:7:::
    - [login]:[password]:[last_change]:[min_age]:[max_age]:[warning]:[inactive]:[expiration]:[reserved]

    Password field (split by `$`):
    - modifier
    - algorithm
    - salt
    - password hash

    Password algorithms [3]:
    - '1' - md5crypt
    - '2a' - bcrypt (Blowfish)
    - '2b' - bcrypt (Blowfish)
    - '2x' - bcrypt (Blowfish)
    - '2y' - bcrypt (Blowfish)
    - '3' - NTHASH
    - '5' - sha256crypt
    - '6' - sha512crypt
    - '7' - scrypt
    - 'y' - yescrypt
    - '8' - PBKDF2 with different implementations
    - 'gy' - gost-yescrypt
    - 'md5' - Solaris MD5
    - 'sha1' - PBKDF1 with SHA-1
    - none of the above - DES

    Password modifiers:

    | Modifier | Locked | Algorithm | Salt | Hash | Comment                                                   |
    |----------|--------|-----------|------|------|-----------------------------------------------------------|
    | ' '      | False  | None      | None | None | password not required to log in                           |
    | '*'      | True   | None      | None | None | password authentication disabled, can use `su` or SSH-key |
    | '!!'     | True   | None      | None | None | account inactivated by admin                              |
    | '!'      | True   | yes       | yes  | yes  | password authentication disabled, can use `su` or SSH-key |
    | ''       | False  | yes       | yes  | yes  | normal account                                            |

    Example:
    - !$6$wXtY9ZoG$MzaxvKfj3Z8F9G8wKz7LU0
    - [modifier]$[algorithm]$[salt]$[hash]
    - modifier: !
    - locked: True
    - algorithm: sha512crypt
    - salt: wXtY9ZoG
    - hash: MzaxvKfj3Z8F9G8wKz7LU0

    >>> DATA = [
    ...     ['alice', '$6$salt$hash', '10957', '0', '99999', '7', '', '', ''],
    ...     ['bob', '*', '10957', '0', '99999', '7', '', '', ''],
    ...     ['carol', '*', '10957', '0', '99999', '7', '', '', ''],
    ... ]
    >>>
    >>> asshadow(DATA)  # doctest: +NORMALIZE_WHITESPACE
    {'alice': {'shadow_password': '$6$salt$hash',
               'shadow_last_change': datetime.date(2000, 1, 1),
               'shadow_min_age': 0,
               'shadow_max_age': 99999,
               'shadow_warning': 7,
               'shadow_inactive': None,
               'shadow_expiration': None,
               'shadow_reserved': None,
               'shadow_locked': False,
               'shadow_algorithm': 'sha512crypt',
               'shadow_salt': 'salt',
               'shadow_hash': 'hash'},
     'bob': {'shadow_password': '*',
             'shadow_last_change': datetime.date(2000, 1, 1),
             'shadow_min_age': 0,
             'shadow_max_age': 99999,
             'shadow_warning': 7,
             'shadow_inactive': None,
             'shadow_expiration': None,
             'shadow_reserved': None,
             'shadow_locked': True,
             'shadow_algorithm': None,
             'shadow_salt': None,
             'shadow_hash': None},
     'carol': {'shadow_password': '*',
               'shadow_last_change': datetime.date(2000, 1, 1),
               'shadow_min_age': 0, 'shadow_max_age': 99999,
               'shadow_warning': 7, 'shadow_inactive': None,
               'shadow_expiration': None,
               'shadow_reserved': None,
               'shadow_locked': True,
               'shadow_algorithm': None,
               'shadow_salt': None,
               'shadow_hash': None}}
    """
    result = {}
    for login, *values in records:
        result[login] = {
            'shadow_password': asstr(values[0]),
            'shadow_last_change': asdate(values[1]),
            'shadow_min_age': asint(values[2]),
            'shadow_max_age': asint(values[3]),
            'shadow_warning': asint(values[4]),
            'shadow_inactive': asint(values[5]),
            'shadow_expiration': asdate(values[6]),
            'shadow_reserved': asstr(values[7]),
        } | aspassword(values[0])
    return result


def filter_accounts(logins, passwd, shadow, groups):
    """
    Filter accounts based on criteria
    1. For each login, combine information from passwd, shadow, and groups
    2. Filter accounts based on criteria (e.g., uid >= 1000)
    3. Return a list of dictionaries containing account information

    >>> logins = ['alice', 'bob', 'carol']
    >>> passwd = {
    ...     'alice': {'passwd_uid': 1000, 'passwd_comment': 'Alice', 'passwd_home': '/home/alice'},
    ...     'bob': {'passwd_uid': 1001, 'passwd_comment': 'Bob', 'passwd_home': '/home/bob'},
    ...     'carol': {'passwd_uid': 999, 'passwd_comment': 'Carol', 'passwd_home': '/home/carol'},
    ... }
    >>> shadow = {
    ...     'alice': {'shadow_password': '$6$salt$hash', 'shadow_locked': False, 'shadow_algorithm': 'sha512crypt', 'shadow_salt': 'salt', 'shadow_hash': 'hash'},
    ...     'bob': {'shadow_password': '*', 'shadow_locked': True, 'shadow_algorithm': None, 'shadow_salt': None, 'shadow_hash': None},
    ...     'carol': {'shadow_password': '*', 'shadow_locked': True, 'shadow_algorithm': None, 'shadow_salt': None, 'shadow_hash': None},
    ... }
    >>> groups = {
    ...     'alice': {'groups_names': ['users', 'staff']},
    ...     'bob': {'groups_names': ['users']},
    ...     'carol': {'groups_names': []},
    ... }
    >>> filter_accounts(logins, passwd, shadow, groups)  # doctest: +NORMALIZE_WHITESPACE
    [{'passwd_uid': 1000, 'passwd_comment': 'Alice', 'passwd_home': '/home/alice', 'shadow_password': '$6$salt$hash', 'shadow_locked': False, 'shadow_algorithm': 'sha512crypt', 'shadow_salt': 'salt', 'shadow_hash': 'hash', 'groups_names': ['users', 'staff']},
     {'passwd_uid': 1001, 'passwd_comment': 'Bob', 'passwd_home': '/home/bob', 'shadow_password': '*', 'shadow_locked': True, 'shadow_algorithm': None, 'shadow_salt': None, 'shadow_hash': None, 'groups_names': ['users']}]
    """
    result = []
    for login in logins:
        p = passwd.get(login, {})
        s = shadow.get(login, {})
        g = groups.get(login, {'groups_names': []})
        account = p | s | g
        if account['passwd_uid'] >= 1000:
            result.append(account)
    return result


def main():
    logins = aslogins(asrecords(read(FILE_PASSWD)))
    passwd = aspasswd(asrecords(read(FILE_PASSWD)))
    shadow = asshadow(asrecords(read(FILE_SHADOW)))
    groups = asmember(asgroups(asrecords(read(FILE_GROUPS))))
    return filter_accounts(logins, passwd, shadow, groups)


result = main()
