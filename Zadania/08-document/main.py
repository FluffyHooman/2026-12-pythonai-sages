from datetime import date, timedelta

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


def asstr(string, default=None):
    if string != '':
        return string
    else:
        return default


def asint(string, default=None):
    try:
        return int(string)
    except ValueError:
        return default


def asdate(string, since=date(1970,1,1), default=None):
    try:
        return since + timedelta(days=int(string))
    except ValueError:
        return default


def aslist(string, delimiter=',', default=[]):
    if string != '':
        return string.split(delimiter)
    else:
        return default


def read(file, mode='rt', encoding='utf-8'):
    with open(file, mode=mode, encoding=encoding) as file:
        return file.read()


def asrecords(string, delimiter=':', comment='#'):
    return [x.split(delimiter)
            for x in string.splitlines()
            if not x.startswith(comment)
            and not x.isspace()]


def asmember(groups):
    result = {}
    for group in groups:
        for member in group['members']:
            if member not in result:
                result[member] = {'groups_names': []}
            result[member]['groups_names'].append(group['name'])
    return result


def aslogins(records):
    return [login for login,*values in records]


def aspassword(string):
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
