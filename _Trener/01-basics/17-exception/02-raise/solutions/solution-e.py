def login(username, password):
    if username == 'alice' and password == 'secret':
        print('User logged-in')
    else:
        raise PermissionError('Invalid username and/or password')