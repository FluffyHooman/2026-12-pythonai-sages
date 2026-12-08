"""Parse and combine account data from Unix passwd, shadow, and group files.

The module creates small example ``etc_*`` files, exposes conversion helpers,
and provides :func:`main` to return non-system accounts with UID 1000 or
higher.
"""

from datetime import date, timedelta
from pathlib import Path

_DIRECTORY = Path(__file__).resolve().parent
FILE_PASSWD = str(_DIRECTORY / 'etc_passwd.txt')
FILE_SHADOW = str(_DIRECTORY / 'etc_shadow.txt')
FILE_GROUPS = str(_DIRECTORY / 'etc_groups.txt')
FILE_GROUP = FILE_GROUPS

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


def asstr(string, default=None):
    """Return a non-empty string or a fallback value.

    Args:
        string: String to validate.
        default: Value returned when ``string`` is empty.

    Returns:
        ``string`` when it is not empty; otherwise ``default``.
    """
    if string != '':
        return string
    else:
        return default


def asint(string, default=None):
    """Convert a string to an integer.

    Args:
        string: Value to convert.
        default: Value returned when conversion fails.

    Returns:
        An integer, or ``default`` for a non-integer string.
    """
    try:
        return int(string)
    except (TypeError, ValueError):
        return default


def asdate(string, since=date(1970,1,1), default=None):
    """Convert an epoch-day offset to a date.

    Args:
        string: Number of days since ``since``.
        since: Base date used for conversion.
        default: Value returned when conversion fails.

    Returns:
        The calculated date, or ``default`` for an invalid offset.
    """
    try:
        return since + timedelta(days=int(string))
    except (OverflowError, TypeError, ValueError):
        return default


def aslist(string, delimiter=',', default=None):
    """Split a delimiter-separated string into a list.

    Args:
        string: String to split.
        delimiter: Separator used by :meth:`str.split`.
        default: Value returned when ``string`` is empty. Defaults to an empty
            list.

    Returns:
        A list of fields, or ``default`` for an empty string.
    """
    if string != '':
        return string.split(delimiter)
    else:
        return [] if default is None else default


def read(file, mode='rt', encoding='utf-8'):
    """Read text or binary content from a file.

    Args:
        file: Path or file name to open.
        mode: File open mode.
        encoding: Text encoding used when mode is text.

    Returns:
        The file content.
    """
    with open(file, mode=mode, encoding=encoding) as file:
        return file.read()


def asrecords(string, delimiter=':', comment='#'):
    """Parse delimited lines while ignoring comments and blank lines.

    Args:
        string: Multi-line text to parse.
        delimiter: Field delimiter.
        comment: Prefix marking comment lines.

    Returns:
        A list of lists containing the fields from each record.
    """
    return [x.split(delimiter)
            for x in string.splitlines()
            if not x.startswith(comment)
            and x.strip()]


def asmember(groups):
    """Create a login-to-groups mapping.

    Args:
        groups: Group dictionaries produced by :func:`asgroups`.

    Returns:
        A dictionary keyed by member login, with each value containing a
        ``groups_names`` list.
    """
    result = {}
    for group in groups:
        for member in group['members']:
            if member not in result:
                result[member] = {'groups_names': []}
            result[member]['groups_names'].append(group['name'])
    return result


def aslogins(records):
    """Extract login names from account records.

    Args:
        records: Parsed records where the first field is the login.

    Returns:
        Login names in record order.
    """
    return [login for login,*values in records]


def aspassword(string):
    """Decode a shadow password field.

    Args:
        string: Password field from ``/etc/shadow``.

    Returns:
        A dictionary describing lock state, recognized hash algorithm, salt,
        and hash value.
    """
    algorithm = None
    hash = None
    locked = None
    salt = None
    password = None
    fields = string.split('$') if isinstance(string, str) else []
    match fields:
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
    """Convert parsed passwd records into an indexed dictionary.

    Args:
        records: Parsed ``/etc/passwd`` records.

    Returns:
        A dictionary keyed by login containing normalized passwd fields.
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
    """Convert parsed group records into normalized dictionaries.

    Args:
        records: Parsed ``/etc/group`` records.

    Returns:
        A list of dictionaries containing name, password, GID, and members.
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
    """Convert parsed shadow records into an indexed dictionary.

    Args:
        records: Parsed ``/etc/shadow`` records.

    Returns:
        A dictionary keyed by login containing normalized aging and password
        fields.
    """
    result = {}
    for login, *values in records:
        values = (values + [None] * 8)[:8]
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
    """Combine account data and select regular user accounts.

    Args:
        logins: Logins to consider.
        passwd: Passwd data indexed by login.
        shadow: Shadow data indexed by login.
        groups: Member data indexed by login.

    Returns:
        A list of combined dictionaries for accounts whose UID is at least
        1000.
    """
    result = []
    for login in logins:
        p = passwd.get(login, {})
        s = shadow.get(login, {})
        g = groups.get(login, {'groups_names': []})
        account = p | s | g
        uid = account.get('passwd_uid')
        if uid is not None and uid >= 1000:
            result.append(account)
    return result


def main():
    """Load the example account files and return regular user accounts.

    Returns:
        Combined passwd, shadow, and group dictionaries for UIDs 1000 and
        greater.
    """
    logins = aslogins(asrecords(read(FILE_PASSWD)))
    passwd = aspasswd(asrecords(read(FILE_PASSWD)))
    shadow = asshadow(asrecords(read(FILE_SHADOW)))
    groups = asmember(asgroups(asrecords(read(FILE_GROUPS))))
    return filter_accounts(logins, passwd, shadow, groups)


result = main()
