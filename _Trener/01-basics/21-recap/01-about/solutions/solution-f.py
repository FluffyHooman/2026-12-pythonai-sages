def asshadow(records, delimiter='$'):
    result = {}
    for record in records:
        login = record[0]
        password = record[1]
        algorithm = None
        salt = None
        hash = None

        if password == ' ':
            locked = False
        elif password == '*':
            locked = True
        elif password == '!!':
            locked = True
        else:
            modifier, algorithm, salt, hash = password.split(delimiter)
            algorithm = ALGORITHMS.get(algorithm)
            if modifier == '!':
                locked = True
            else:
                locked = False

        result[login] = {
            'login': login,
            'password_last_changed': record[2],
            'password_min_age': record[3],
            'password_max_age': record[4],
            'password_warning_period': record[5],
            'password_inactivity_period': record[6],
            'account_expiration_date': record[7],
            'reserved': record[8],
            'account_locked': locked,
            'password_algorithm': algorithm,
            'password_salt': salt,
            'password_hash': hash,
        }
    return result