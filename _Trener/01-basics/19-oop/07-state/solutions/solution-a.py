class User:
    def __init__(self, firstname, lastname):
        self.firstname = firstname
        self.lastname = lastname
        self.authenticated = False

    def is_authenticated(self):
        if self.authenticated is True:
            return True
        else:
            return False