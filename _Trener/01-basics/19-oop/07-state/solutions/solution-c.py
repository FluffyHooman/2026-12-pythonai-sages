class User:
    def __init__(self, firstname, lastname):
        self.firstname = firstname
        self.lastname = lastname
        self.authenticated = False

    def login(self):
        self.authenticated = True

    def logout(self):
        self.authenticated = False

    def is_authenticated(self):
        if self.authenticated is True:
            return True
        else:
            return False

    def set_name(self, firstname, lastname):
        if not self.is_authenticated():
            raise PermissionError('User is not authenticated')
        self.firstname = firstname
        self.lastname = lastname