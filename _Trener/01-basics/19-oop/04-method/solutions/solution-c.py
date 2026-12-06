class User:
    def login(self, username, password):
        if username == 'alice' and password == 'secret':
            print('User logged-in')
        else:
            raise PermissionError('Invalid username or password')

    def logout(self):
        print('User logged-out')