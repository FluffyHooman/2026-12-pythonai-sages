def login(username, password):
    exist = any(user['username'] == username for user in DATA)
    authorized = any(user['username'] == username and user['password'] == password for user in DATA)

    if not exist:
        raise User.DoesNotExist

    if not authorized:
        raise User.InvalidCredentials

    return User(username)