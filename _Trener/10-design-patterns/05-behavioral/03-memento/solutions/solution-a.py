class User:
    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.history = []

    def set_password(self, new_password):
        self.history.append(self.password)
        self.password = new_password

    def undo(self):
        previous_password = self.history.pop()
        self.password = previous_password