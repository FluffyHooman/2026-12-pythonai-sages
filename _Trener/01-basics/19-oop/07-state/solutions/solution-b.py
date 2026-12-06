class User:
    def __init__(self, firstname, lastname):
        self.firstname = firstname
        self.lastname = lastname
        self.authenticated = False

    def login(self):
        self.authenticated = True

    def logout(self):
        self.authenticated = False